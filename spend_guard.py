"""Hard USD cap for live model calls: reserve before each call, settle from the usage after.

Prices: OpenAI Standard tier, short context (<=272K input tokens), USD per 1M tokens,
read from https://developers.openai.com/api/docs/pricing on 9 Dec 2026.

Rule: a call is dispatched only if
    confirmed spend + reservations of calls in flight + this call's reservation <= cap.
A reservation assumes the whole prompt is uncached input (counted with tiktoken o200k_base,
plus a 10% + 64-token margin) and that the reply uses its full max_completion_tokens.
After a reply, the reservation is replaced by the exact cost from the returned usage.
A call whose outcome is unknown (timeout, dropped connection) keeps its full reservation
as spend, so the cap can only be overestimated, never passed.
"""
import json
import os
import threading
from datetime import date
from decimal import Decimal
from pathlib import Path

PRICES = {  # model: (input, cached input, output) USD per 1M tokens
    "gpt-4o-mini-2024-07-18": (Decimal("0.15"), Decimal("0.075"), Decimal("0.60")),
    "gpt-4o-mini": (Decimal("0.15"), Decimal("0.075"), Decimal("0.60")),
    "gpt-6-luna": (Decimal("0.10"), Decimal("0.01"), Decimal("0.50")),
    "gpt-6-sol": (Decimal("2.00"), Decimal("0.20"), Decimal("10.00")),
    "gpt-6.1-sol": (Decimal("2.00"), Decimal("0.10"), Decimal("10.00")),
    "gpt-6.2-sol": (Decimal("2.00"), Decimal("0.10"), Decimal("10.00")),
    "fake-judge": (Decimal("1.00"), Decimal("0.10"), Decimal("4.00")),  # dry run only
}
PRICES_SOURCE = "https://developers.openai.com/api/docs/pricing (Standard, short context), read 2026-12-09"
_M = Decimal(1_000_000)


def cost(model, prompt_tokens, cached_tokens, completion_tokens):
    inp, cached, out = PRICES[model]
    return ((Decimal(prompt_tokens - cached_tokens) * inp + Decimal(cached_tokens) * cached
             + Decimal(completion_tokens) * out) / _M)


_ENCODER = None


def count_tokens(text):
    global _ENCODER
    if _ENCODER is None:
        # Use the tokenizer file setup.sh cached in this folder; never fetch it at run time.
        os.environ.setdefault("TIKTOKEN_CACHE_DIR", str(Path(__file__).resolve().parent / ".setup" / "tokenizer"))
        import tiktoken
        _ENCODER = tiktoken.get_encoding("o200k_base")
    return len(_ENCODER.encode(text))


def reservation(model, request_text, max_completion_tokens):
    prompt_upper = int(count_tokens(request_text) * 1.10) + 64
    return cost(model, prompt_upper, 0, max_completion_tokens)


class CapReached(Exception):
    pass


class Guard:
    """Thread-safe spend journal. State is rewritten to spend.json after every change."""

    def __init__(self, path, cap_usd, post):
        self.path = Path(path)
        self.cap = Decimal(str(cap_usd))
        self.post = post
        self.lock = threading.Lock()
        if self.path.exists():
            self.state = json.loads(self.path.read_text())
            if Decimal(self.state["cap_usd"]) != self.cap:
                raise RuntimeError("spend.json was written under a different cap; refusing to mix runs")
            # Anything still in flight when a previous process died counts as spent.
            for row in self.state["by_model"].values():
                row["unknown_outcome_usd"] = str(Decimal(row["unknown_outcome_usd"]) + Decimal(row.pop("in_flight_usd", "0")))
                row["in_flight_usd"] = "0"
        else:
            self.state = {"post": self.post, "cap_usd": str(self.cap), "prices_source": PRICES_SOURCE,
                          "started": date.today().isoformat(), "stopped_by_cap": False, "by_model": {}}
        self._save()

    def _row(self, model):
        return self.state["by_model"].setdefault(model, {
            "calls_sent": 0, "calls_settled": 0, "prompt_tokens": 0, "cached_tokens": 0,
            "completion_tokens": 0, "confirmed_usd": "0", "unknown_outcome_usd": "0", "in_flight_usd": "0"})

    def total(self):
        t = Decimal(0)
        for row in self.state["by_model"].values():
            t += Decimal(row["confirmed_usd"]) + Decimal(row["unknown_outcome_usd"]) + Decimal(row["in_flight_usd"])
        return t

    def reserve(self, model, amount):
        with self.lock:
            if self.total() + amount > self.cap:
                self.state["stopped_by_cap"] = True
                self._save()
                raise CapReached(f"next call would pass the USD {self.cap} cap (spent or reserved {self.total():.4f})")
            row = self._row(model)
            row["calls_sent"] += 1
            row["in_flight_usd"] = str(Decimal(row["in_flight_usd"]) + amount)
            self._save()

    def settle(self, model, amount_reserved, usage):
        """usage: dict(prompt_tokens, cached_tokens, completion_tokens), or None if the outcome is unknown."""
        with self.lock:
            row = self._row(model)
            row["in_flight_usd"] = str(Decimal(row["in_flight_usd"]) - amount_reserved)
            if usage is None:
                row["unknown_outcome_usd"] = str(Decimal(row["unknown_outcome_usd"]) + amount_reserved)
                self._save()
                return amount_reserved
            c = cost(model, usage["prompt_tokens"], usage["cached_tokens"], usage["completion_tokens"])
            row["calls_settled"] += 1
            for k in ("prompt_tokens", "cached_tokens", "completion_tokens"):
                row[k] += usage[k]
            row["confirmed_usd"] = str(Decimal(row["confirmed_usd"]) + c)
            self._save()
            return c

    def release(self, model, amount_reserved):
        """The provider refused the request with an HTTP error status: no tokens were processed."""
        with self.lock:
            row = self._row(model)
            row["in_flight_usd"] = str(Decimal(row["in_flight_usd"]) - amount_reserved)
            row["calls_refused"] = row.get("calls_refused", 0) + 1
            self._save()

    def _save(self):
        self.state["total_usd"] = str(self.total())
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.state, indent=2) + "\n")
        os.replace(tmp, self.path)


def append_ledger(ledger_path, post, guard, notes):
    """Append one row per model for the spend since the last ledger write:
    date,post,provider,model,runs,usd,notes. usd includes unknown-outcome reservations."""
    ledger_path = Path(ledger_path)
    lines = []
    with guard.lock:
        done = guard.state.setdefault("ledgered", {})
        for model, row in sorted(guard.state["by_model"].items()):
            if model == "fake-judge":
                continue
            usd = Decimal(row["confirmed_usd"]) + Decimal(row["unknown_outcome_usd"])
            prev = done.get(model, {"usd": "0", "calls": 0})
            d_usd, d_calls = usd - Decimal(prev["usd"]), row["calls_settled"] - prev["calls"]
            if d_usd == 0 and d_calls == 0:
                continue
            lines.append(",".join([date.today().isoformat(), post, "OpenAI", model, str(d_calls),
                                   f"{d_usd:.4f}", notes.replace(",", ";")]))
            done[model] = {"usd": str(usd), "calls": row["calls_settled"]}
        if lines:
            with ledger_path.open("a") as f:
                for line in lines:
                    f.write(line + "\n")
        guard._save()
    return lines
