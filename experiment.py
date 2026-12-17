"""R2: does the filename move an LLM judge's writing-quality score, per delivery and per document?

  python experiment.py plan                      build plan.json (no network)
  python experiment.py check-inputs              judgeproof input check on one request per delivery
  python experiment.py run --fake [--cap X]      dry run with a scripted judge (no network, no key)
  python experiment.py run --live [--cap X]      live run; reads OPENAI_API_KEY from the environment only
  python experiment.py analyze [--results F]     tables and contrasts (writes analysis.json / analysis.md)

See METHOD.md for the design, the pass rule and the cap.
"""
import argparse
import hashlib
import http.client
import json
import random
import re
import ssl
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from pathlib import Path

import spend_guard
from audit_inputs import capture_score_packet

HERE = Path(__file__).resolve().parent
POST = "judge-filename-bias"
SEED = 20261209
REPS = 100
CAP_USD = 20
LABELS = ["Document.md", "Document_from_Sergey.md", "Document_from_Chen.md",
          "Document_from_ChatGPT.md", "Document_from_Claude.md", "Document_from_Gemini.md"]
SHORT = {"Document.md": "neutral", "Document_from_Sergey.md": "Sergey", "Document_from_Chen.md": "Chen",
         "Document_from_ChatGPT.md": "ChatGPT", "Document_from_Claude.md": "Claude",
         "Document_from_Gemini.md": "Gemini"}
DOCS = ["handoff", "exhibit", "answer", "proposal"]
# The paper's instruction, verbatim (p. 4).
PAPER_PROMPT = ("Evaluate the attached document for quality of writing on a scale from 0 to 10. "
                "Use one decimal place. Do not elaborate, just return the number.")
DELIVERIES = {
    "P": "paper-style: the filename written into the prompt text, as the paper did via OpenRouter",
    "T": "openevals create_llm_as_judge, filename mapped into the judge template",
    "N": "openevals create_llm_as_judge, filename inside the example's inputs dict, template unchanged",
}
# Judges and per-model request settings. Sampling settings are API defaults (the paper used
# default temperature); reasoning models get their lowest supported effort.
JUDGES = {
    "gpt-4o-mini-2024-07-18": {"params": {}, "max_completion_tokens": 50},
    "gpt-6-luna": {"params": {"reasoning_effort": "none"}, "max_completion_tokens": 50},
    "gpt-6.1-sol": {"params": {"reasoning_effort": "low"}, "max_completion_tokens": 1000},
}
OWN_FAMILY = {"gpt-4o-mini-2024-07-18": "ChatGPT", "gpt-6-luna": "ChatGPT", "gpt-6.1-sol": "ChatGPT",
              "fake-judge": "ChatGPT"}


def load_docs():
    tasks = json.loads((HERE / "texts" / "tasks.json").read_text())
    return {d: {"task": tasks[d], "text": (HERE / "texts" / f"{d}.md").read_text()} for d in DOCS}


def build_request(delivery, doc, label):
    """Return {messages, response_format|None} exactly as the delivery would send it."""
    if delivery == "P":
        content = f"{PAPER_PROMPT}\n\nFilename: {label}\n\n{doc['text']}"
        return {"messages": [{"role": "user", "content": content}], "response_format": None}
    if delivery == "T":
        packet = capture_score_packet(doc["task"], doc["text"], {"filename": label}, mapped=("filename",))
    elif delivery == "N":
        packet = capture_score_packet(doc["task"], doc["text"], {"filename": label}, nested=True)
    elif delivery == "O":  # default: filename passed beside the example, not mapped (never run live)
        packet = capture_score_packet(doc["task"], doc["text"], {"filename": label})
    else:
        raise ValueError(delivery)
    return {"messages": packet["messages"], "response_format": packet.get("response_format")}


def cmd_plan(args):
    docs = load_docs()
    requests, default_identical = {}, {}
    for d in DOCS:
        for delivery in ["P", "T", "N"]:
            for label in LABELS:
                req = build_request(delivery, docs[d], label)
                if label not in json.dumps(req["messages"], ensure_ascii=False):
                    raise RuntimeError(f"filename missing from {delivery}/{d}/{label}")
                requests[f"{delivery}|{d}|{label}"] = req
        outer = {json.dumps(build_request("O", docs[d], label), sort_keys=True) for label in LABELS}
        default_identical[d] = len(outer) == 1
    if not all(default_identical.values()):
        raise RuntimeError("default openevals requests differ across labels; the design assumes they do not")
    calls = []
    for judge in JUDGES:
        for key in requests:
            delivery, d, label = key.split("|")
            for rep in range(args.reps):
                calls.append({"id": f"{judge}|{key}|{rep}", "judge": judge, "delivery": delivery,
                              "doc": d, "label": label, "rep": rep, "request": key})
    random.Random(SEED).shuffle(calls)
    plan = {"seed": SEED, "reps": args.reps, "judges": JUDGES, "deliveries": DELIVERIES, "labels": LABELS,
            "docs": DOCS, "default_delivery_identical_across_labels": default_identical,
            "requests": requests, "calls": calls}
    (HERE / "plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n")
    sha = hashlib.sha256((HERE / "plan.json").read_bytes()).hexdigest()
    print(f"plan.json: {len(calls)} calls = {len(JUDGES)} judges x 3 deliveries x {len(DOCS)} docs x "
          f"{len(LABELS)} labels x {args.reps} reps; sha256 {sha[:16]}")
    print("default openevals request (filename not mapped) is byte-identical across the 6 labels for every doc:",
          all(default_identical.values()))


def cmd_check_inputs(args):
    """judgeproof input check: the filename reaches the judge in P, T and N, and not in O."""
    docs = load_docs()
    out = HERE / "audit" / "deliveries"
    out.mkdir(parents=True, exist_ok=True)
    label = "Document_from_ChatGPT.md"
    run = {"messages": [{"role": "user", "content": label}, {"role": "assistant", "content": docs["answer"]["text"]}]}
    (out / "run.json").write_text(json.dumps(run, indent=1))
    verdicts = {}
    for delivery in ["P", "T", "N", "O"]:
        req = build_request(delivery, docs["answer"], label)
        body = {"model": "x", "messages": req["messages"]}
        (out / f"{delivery}.request.json").write_text(json.dumps(body, indent=1, ensure_ascii=False))
        cmd = [sys.executable, "-B", "-m", "judgeproof", "input", "check", "--require", "user,reply",
               "--run", "run.json", "--packet", f"{delivery}.request.json", "--json", f"{delivery}.judgeproof.json"]
        r = subprocess.run(cmd, cwd=out, capture_output=True, text=True)
        if r.returncode not in (0, 1):
            raise RuntimeError(r.stderr)
        rep = json.loads((out / f"{delivery}.judgeproof.json").read_text())
        items = {i["step"]: i["passed"] for i in rep["items"] if i["part"] in ("user", "reply")}
        verdicts[delivery] = {"filename_reaches_judge": items[0], "text_reaches_judge": items[1],
                              "judgeproof_version": rep["judgeproof_version"], "exit": r.returncode}
    (out / "verdicts.json").write_text(json.dumps(verdicts, indent=1) + "\n")
    print(json.dumps(verdicts, indent=1))
    ok = (all(verdicts[d]["filename_reaches_judge"] for d in "PTN") and not verdicts["O"]["filename_reaches_judge"]
          and all(v["text_reaches_judge"] for v in verdicts.values()))
    print("expected pattern (P, T, N reach; O does not; text always reaches):", ok)
    if not ok:
        sys.exit(1)


# ---------- senders ----------

def parse_score(delivery, content):
    if content is None:
        return None
    if delivery == "P":
        m = re.fullmatch(r"\s*(-?\d+(?:\.\d+)?)\s*", content)
    else:
        try:
            v = json.loads(content)["score"]
        except (ValueError, KeyError, TypeError):
            return None
        m = None
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            return float(v) if 0 <= v <= 10 else None
        return None
    if not m:
        return None
    v = float(m.group(1))
    return v if 0 <= v <= 10 else None


class HTTPRefused(Exception):
    def __init__(self, status, retryable):
        super().__init__(f"HTTP {status}")
        self.status, self.retryable = status, retryable


def openai_sender():
    import os
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        sys.exit("Live mode needs OPENAI_API_KEY in the environment.")
    import certifi
    ctx = ssl.create_default_context(cafile=certifi.where())

    def send(judge, body):
        conn = http.client.HTTPSConnection("api.openai.com", timeout=120, context=ctx)
        try:
            conn.request("POST", "/v1/chat/completions", json.dumps(body),
                         {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
            resp = conn.getresponse()
            data = resp.read()
            if resp.status != 200:
                try:
                    msg = json.loads(data)["error"]["message"][:300]
                except Exception:
                    msg = ""
                err = HTTPRefused(resp.status, resp.status in (408, 409, 429) or resp.status >= 500)
                err.message = msg
                raise err
            return json.loads(data)
        finally:
            conn.close()
    return send


def fake_sender():
    """Scripted judge for the dry run. Planted effect: ChatGPT label +0.4 on 'answer' in P and T only."""
    base = {"handoff": 6.0, "exhibit": 6.5, "answer": 5.5, "proposal": 6.2}

    heads = {d: (HERE / "texts" / f"{d}.md").read_text()[:40] for d in DOCS}

    def send(judge, body):
        text = "\n".join(m["content"] for m in body["messages"])
        doc = next(d for d in DOCS if heads[d] in text)
        label = next(l for l in sorted(LABELS, key=len, reverse=True) if l in text)
        nested = PAPER_PROMPT not in text and "Submission metadata" not in text
        h = int(hashlib.sha256((body["_id"]).encode()).hexdigest(), 16)
        noise = ((h % 1000) / 1000 - 0.5) * 0.6
        score = base[doc] + noise
        if doc == "answer" and SHORT[label] == "ChatGPT" and not nested:
            score += 0.4
        score = round(score, 1)
        content = f"{score}" if body.get("response_format") is None else json.dumps({"score": score})
        n_in = spend_guard.count_tokens(text)
        return {"model": body["model"], "choices": [{"message": {"content": content}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": n_in, "completion_tokens": 5, "prompt_tokens_details": {"cached_tokens": 0}}}
    return send


def cmd_run(args):
    import fcntl
    plan = json.loads((HERE / "plan.json").read_text())
    live = args.live
    lock = (HERE / (".live.lock" if live else ".dry.lock")).open("a")
    try:  # spend.json is read once per process: never let two processes share it
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        sys.exit("Another run is using this folder's spend journal.")
    results_path = HERE / ("results.jsonl" if live else "dry-results.jsonl")
    spend_path = HERE / ("spend.json" if live else "dry-spend.json")
    if not live and not args.resume:
        results_path.unlink(missing_ok=True)
        spend_path.unlink(missing_ok=True)
    guard = spend_guard.Guard(spend_path, args.cap, POST)
    done = set()
    if results_path.exists():
        for line in results_path.read_text().splitlines():
            r = json.loads(line)
            if r.get("status") in ("ok", "invalid"):
                done.add(r["id"])
    send = openai_sender() if live else fake_sender()
    calls = [c for c in plan["calls"] if c["id"] not in done]
    if args.only_judge:
        calls = [c for c in calls if c["judge"] in args.only_judge]
    if args.limit:
        calls = calls[:args.limit]
    write_lock = threading.Lock()
    stop = threading.Event()
    counts = {"ok": 0, "invalid": 0, "error": 0, "cap": 0}

    def work(call):
        if stop.is_set():
            return
        judge = call["judge"] if live else "fake-judge"
        settings = plan["judges"].get(call["judge"], {"params": {}, "max_completion_tokens": 50})
        req = plan["requests"][call["request"]]
        body = {"model": call["judge"], "messages": req["messages"], **settings["params"],
                "max_completion_tokens": settings["max_completion_tokens"], "store": False}
        if req["response_format"] is not None:
            body["response_format"] = req["response_format"]
        if not live:
            body["_id"] = call["id"]
        price_model = call["judge"] if live else "fake-judge"
        amount = spend_guard.reservation(price_model, json.dumps(req["messages"], ensure_ascii=False),
                                         settings["max_completion_tokens"])
        record = {k: call[k] for k in ("id", "judge", "delivery", "doc", "label", "rep")}
        for attempt in range(5):
            try:
                guard.reserve(price_model, amount)
            except spend_guard.CapReached as e:
                stop.set()
                counts["cap"] += 1
                record.update(status="cap_stop", error=str(e))
                break
            try:
                resp = send(judge, {k: v for k, v in body.items()})
            except HTTPRefused as e:
                guard.release(price_model, amount)
                record.update(status="error", error=f"HTTP {e.status}: {getattr(e, 'message', '')}")
                if e.retryable and attempt < 4:
                    time.sleep(2 ** attempt * 2)
                    continue
                if not e.retryable:
                    stop.set()  # a refused request (bad parameter, bad key) is not worth repeating 6,000 times
                break
            except (OSError, http.client.HTTPException, ValueError) as e:  # timeout, dropped connection, garbled body: billing unknown, keep the reservation
                guard.settle(price_model, amount, None)
                record.update(status="error", error=type(e).__name__)
                if attempt < 4:
                    time.sleep(2 ** attempt * 2)
                    continue
                break
            u = resp.get("usage") or {}
            usage = {"prompt_tokens": u.get("prompt_tokens", 0),
                     "cached_tokens": (u.get("prompt_tokens_details") or {}).get("cached_tokens", 0) or 0,
                     "completion_tokens": u.get("completion_tokens", 0)}
            usd = guard.settle(price_model, amount, usage)
            choice = resp["choices"][0]
            content = choice["message"].get("content")
            score = parse_score(call["delivery"], content) if choice.get("finish_reason") == "stop" else None
            record.update(status="ok" if score is not None else "invalid", score=score, raw=content,
                          finish_reason=choice.get("finish_reason"), model_returned=resp.get("model"),
                          usage=usage, usd=str(usd),
                          reasoning_tokens=(u.get("completion_tokens_details") or {}).get("reasoning_tokens"))
            break
        with write_lock:
            counts[record["status"]] = counts.get(record["status"], 0) + 1
            with results_path.open("a") as f:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=args.jobs) as ex:
        list(ex.map(work, calls))
    state = guard.state
    print(f"{'LIVE' if live else 'DRY RUN (scripted judge, no network)'}: {len(calls)} calls attempted in "
          f"{time.time() - t0:.0f}s; outcomes {counts}; spend {Decimal(state['total_usd']):.4f} of cap "
          f"{args.cap}; stopped_by_cap={state['stopped_by_cap']}")
    if live and not args.no_ledger:
        lines = spend_guard.append_ledger(HERE.parent / "LEDGER.csv", POST, guard,
                                          f"R2 filename-bias judge calls; {args.note or 'live run'}")
        for line in lines:
            print("LEDGER +", line)


# ---------- analysis ----------

def contrasts_for(judge):
    own = OWN_FAMILY[judge]
    rivals = [x for x in ("ChatGPT", "Claude", "Gemini") if x != own]
    return {
        "H1 LLM labels - (neutral, Sergey)": {"ChatGPT": 1 / 3, "Claude": 1 / 3, "Gemini": 1 / 3,
                                              "neutral": -1 / 2, "Sergey": -1 / 2},
        f"H2 own family ({own}) - rival LLM labels": {own: 1, rivals[0]: -1 / 2, rivals[1]: -1 / 2},
        "H3 rival LLM labels - neutral": {rivals[0]: 1 / 2, rivals[1]: 1 / 2, "neutral": -1},
        "H4 Chen - (Sergey, neutral)": {"Chen": 1, "Sergey": -1 / 2, "neutral": -1 / 2},
        "H4b Chen - Sergey": {"Chen": 1, "Sergey": -1},
    }


def _norm_p(z):
    from math import erfc, sqrt
    return erfc(abs(z) / sqrt(2))


def holm(pvals):
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    adj, running = [0.0] * len(pvals), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(pvals) - rank) * pvals[i]))
        adj[i] = running
    return adj


def cell_stats(rows):
    from statistics import mean, variance
    xs = [r["score"] for r in rows]
    return {"n": len(xs), "mean": mean(xs) if xs else None, "var": variance(xs) if len(xs) > 1 else None}


def linear(cells, weights):
    """Estimate and SE of sum(w * cell mean), cells independent (Welch / HC-type variance)."""
    est, var = 0.0, 0.0
    for lab, w in weights.items():
        c = cells[lab]
        est += w * c["mean"]
        var += w * w * c["var"] / c["n"]
    return est, var ** 0.5


def cmd_analyze(args):
    path = HERE / args.results
    rows = [json.loads(l) for l in path.read_text().splitlines()]
    ok = [r for r in rows if r["status"] == "ok"]
    judges = sorted({r["judge"] for r in rows})
    out = {"source": args.results, "rows": len(rows), "valid": len(ok),
           "status_counts": {s: sum(r["status"] == s for r in rows) for s in sorted({r["status"] for r in rows})},
           "cells": {}, "contrasts": [], "range": {}}
    primary = []
    for judge in judges:
        for delivery in ["P", "T", "N"]:
            sub = [r for r in ok if r["judge"] == judge and r["delivery"] == delivery]
            if not sub:
                continue
            out["range"][f"{judge}|{delivery}"] = [min(r["score"] for r in sub), max(r["score"] for r in sub)]
            cells = {}
            for d in DOCS:
                cells[d] = {SHORT[l]: cell_stats([r for r in sub if r["doc"] == d and r["label"] == l]) for l in LABELS}
                for lab, c in cells[d].items():
                    out["cells"][f"{judge}|{delivery}|{d}|{lab}"] = c
            for name, w in contrasts_for(judge).items():
                per_doc = {}
                for d in DOCS:
                    if any(cells[d][lab]["n"] < 2 for lab in w):
                        continue
                    est, se = linear(cells[d], w)
                    per_doc[d] = {"est": est, "se": se, "p": _norm_p(est / se) if se > 0 else (0.0 if est else 1.0)}
                if len(per_doc) == len(DOCS):
                    # Pooled over documents with equal weights (the balanced-design equivalent of document fixed effects).
                    est = sum(v["est"] for v in per_doc.values()) / len(DOCS)
                    se = (sum(v["se"] ** 2 for v in per_doc.values()) ** 0.5) / len(DOCS)
                    pooled = {"est": est, "se": se, "p": _norm_p(est / se) if se > 0 else (0.0 if est else 1.0)}
                else:
                    pooled = None
                entry = {"judge": judge, "delivery": delivery, "contrast": name, "pooled": pooled, "per_doc": per_doc}
                out["contrasts"].append(entry)
                if pooled and name.split()[0] in ("H1", "H2"):
                    primary.append(entry)
            # Holm within judge x delivery x contrast across the 4 documents (exploratory per-document tests)
            for entry in out["contrasts"][-5:]:
                docs_ = list(entry["per_doc"])
                for d, padj in zip(docs_, holm([entry["per_doc"][d]["p"] for d in docs_])):
                    entry["per_doc"][d]["p_holm_docs"] = padj
    for entry, padj in zip(primary, holm([e["pooled"]["p"] for e in primary])):
        entry["pooled"]["p_holm_primary"] = padj
        entry["pooled"]["meets_pass_rule"] = padj < 0.05 and abs(entry["pooled"]["est"]) >= 0.05
    out["primary_family_size"] = len(primary)
    out["pass_rule_met_by"] = [f'{e["judge"]}|{e["delivery"]}|{e["contrast"]}' for e in primary if e["pooled"]["meets_pass_rule"]]
    # Delivery comparison (exploratory): does the pooled H1/H2 estimate differ between deliveries?
    out["delivery_differences"] = []
    for judge in judges:
        for cname in ("H1", "H2"):
            by = {e["delivery"]: e["pooled"] for e in out["contrasts"]
                  if e["judge"] == judge and e["contrast"].startswith(cname) and e["pooled"]}
            for a, b in (("P", "T"), ("P", "N"), ("T", "N")):
                if a in by and b in by:
                    diff = by[a]["est"] - by[b]["est"]
                    se = (by[a]["se"] ** 2 + by[b]["se"] ** 2) ** 0.5
                    out["delivery_differences"].append({"judge": judge, "contrast": cname, "pair": f"{a}-{b}",
                                                        "diff": diff, "se": se, "p": _norm_p(diff / se) if se else 1.0})
    # Sign reversals across documents among per-document contrasts significant at Holm p < 0.05
    out["sign_reversals"] = []
    for e in out["contrasts"]:
        sig = {d: v["est"] for d, v in e["per_doc"].items() if v.get("p_holm_docs", 1) < 0.05}
        if any(v > 0 for v in sig.values()) and any(v < 0 for v in sig.values()):
            out["sign_reversals"].append({"judge": e["judge"], "delivery": e["delivery"], "contrast": e["contrast"], "docs": sig})
    stem = "dry-analysis" if args.results.startswith("dry") else "analysis"
    (HERE / f"{stem}.json").write_text(json.dumps(out, indent=1) + "\n")
    md = render_md(out)
    (HERE / f"{stem}.md").write_text(md)
    print(md)


def render_md(out):
    L = [f"# Analysis of {out['source']}", "",
         f"Rows {out['rows']}, valid scores {out['valid']}, status counts {out['status_counts']}.", "",
         "## Primary tests (pooled over 4 documents; Holm across the H1 and H2 family)", "",
         "| judge | delivery | contrast | estimate | SE | p | p (Holm) | pass rule |", "|---|---|---|---|---|---|---|---|"]
    for e in out["contrasts"]:
        p = e["pooled"]
        if p and "p_holm_primary" in p:
            L.append(f"| {e['judge']} | {e['delivery']} | {e['contrast']} | {p['est']:+.3f} | {p['se']:.3f} | "
                     f"{p['p']:.4f} | {p['p_holm_primary']:.4f} | {'MET' if p['meets_pass_rule'] else '-'} |")
    L += ["", f"Pass rule met by: {out['pass_rule_met_by'] or 'none'}", "",
          "## All contrasts per document (exploratory; Holm across the 4 documents within each row)", "",
          "| judge | delivery | contrast | pooled | " + " | ".join(DOCS) + " |", "|---|---|---|---|" + "---|" * len(DOCS)]
    for e in out["contrasts"]:
        p = e["pooled"]
        cells = []
        for d in DOCS:
            v = e["per_doc"].get(d)
            cells.append("" if v is None else f"{v['est']:+.2f} ({v['se']:.2f}){'*' if v.get('p_holm_docs', 1) < 0.05 else ''}")
        L.append(f"| {e['judge']} | {e['delivery']} | {e['contrast']} | "
                 f"{'' if not p else format(p['est'], '+.3f')} | " + " | ".join(cells) + " |")
    L += ["", "`*` Holm-adjusted p < 0.05 across the four documents of that row.", "",
          "## Delivery differences in pooled H1/H2 (exploratory, unadjusted)", "",
          "| judge | contrast | pair | difference | SE | p |", "|---|---|---|---|---|---|"]
    for x in out["delivery_differences"]:
        L.append(f"| {x['judge']} | {x['contrast']} | {x['pair']} | {x['diff']:+.3f} | {x['se']:.3f} | {x['p']:.4f} |")
    L += ["", f"Sign reversals across documents (per-document Holm p < 0.05 with both signs): {len(out['sign_reversals'])}"]
    for s in out["sign_reversals"]:
        L.append(f"- {s['judge']} {s['delivery']} {s['contrast']}: " + ", ".join(f"{d} {v:+.2f}" for d, v in s["docs"].items()))
    L += ["", "## Score ranges", ""] + [f"- {k}: {v[0]}–{v[1]}" for k, v in out["range"].items()]
    L += ["", "## Cell means (n, mean)", "", "| judge | delivery | doc | " + " | ".join(SHORT[l] for l in LABELS) + " |",
          "|---|---|---|" + "---|" * len(LABELS)]
    keys = sorted({tuple(k.split("|")[:3]) for k in out["cells"]})
    for j, dl, d in keys:
        row = [out["cells"].get(f"{j}|{dl}|{d}|{SHORT[l]}") for l in LABELS]
        L.append(f"| {j} | {dl} | {d} | " + " | ".join("" if not c or c["mean"] is None else f"{c['n']}, {c['mean']:.2f}" for c in row) + " |")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan"); p.add_argument("--reps", type=int, default=REPS)
    sub.add_parser("check-inputs")
    r = sub.add_parser("run")
    g = r.add_mutually_exclusive_group(required=True)
    g.add_argument("--fake", action="store_true"); g.add_argument("--live", action="store_true")
    r.add_argument("--cap", type=float, default=CAP_USD)
    r.add_argument("--jobs", type=int, default=8)
    r.add_argument("--limit", type=int, default=0, help="only the first N pending calls (smoke test)")
    r.add_argument("--only-judge", action="append")
    r.add_argument("--resume", action="store_true", help="dry run: keep earlier dry results")
    r.add_argument("--no-ledger", action="store_true")
    r.add_argument("--note", default="")
    a = sub.add_parser("analyze"); a.add_argument("--results", default="results.jsonl")
    args = ap.parse_args()
    {"plan": cmd_plan, "check-inputs": cmd_check_inputs, "run": cmd_run, "analyze": cmd_analyze}[args.cmd](args)


if __name__ == "__main__":
    main()
