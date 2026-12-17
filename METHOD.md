# R2 method: what metadata reaches the judge, and does the filename move the score?

Written 9 Dec 2026, before any model was called. Board item: [internal reference removed]. Paper: arXiv 2611.01829v1, Popov, "Same Text, Different Filename: Are LLM Judges Biased?" (Cardiff University). Every paper fact used here is re-checked in [PAPER-NOTES-CHECK.md](PAPER-NOTES-CHECK.md) (last section).

## The question, and what the paper leaves open

Popov gave three judges the same human-written text under six filenames and found the filename moved writing-quality scores. The pooled effects were small (a "typical label effect of 0.1–0.2 points", p. 5). Document-level effects were larger and sometimes reversed sign (Sonnet's own-family contrast: −0.56, −0.49, +0.75 on three texts, p. 7). He sent the filename *in the prompt text*, because OpenRouter dropped uploaded filenames (p. 5). An exploratory run on one model and one text suggests the delivery method changes the bias (p. 8).

Practitioners don't send the filename in the prompt text. Their eval tool builds the judge's request. So R2 asks two questions:

- **Part A (no model):** when an example carries metadata (filename, path, title, source), which of it reaches the judge in two common eval tools? We measure this with judgeproof's input check.
- **Part B (live):** when the filename does reach the judge, does it move the score? We test this per judge, per delivery and per document.

## Tools and versions

- **judgeproof 0.3.0**, installed from [internal reference removed] at `654c5dca31a36ac53e4493b53c0733fc6484a325` (branch `release/0.3`) by `setup.sh`. Its `input check` is unchanged in 0.3.0 from 0.2.0, the release that introduced it.
- **openevals 0.2.6** (LangChain) and **arize-phoenix-evals 3.10.0**. Both are pinned with every dependency in `requirements.lock`, on Python 3.11.

## Part A: what reaches the judge (no model, $0)

`audit_inputs.py` runs each tool's shipped LLM-as-judge evaluator (openevals `create_llm_as_judge` with its `CONCISENESS_PROMPT`; Phoenix `ConcisenessEvaluator`) against an in-memory HTTP transport. A network guard blocks every socket and `.env` read while the capture runs. The script records the exact request body the tool would send. Unique markers stand in for the four metadata fields (`filename`, `path`, `title`, `source`). Each configuration runs twice with different markers, so a coincidental match can't pass.

Three ways an example can carry metadata:

| Configuration | What the user does |
|---|---|
| `outer` | passes metadata beside the example: extra keyword arguments (openevals) or extra columns (Phoenix) |
| `mapped` | names the fields in the judge template |
| `nested` | the example's input payload is a dict that includes the metadata; the template is unchanged |

For each captured request, `judgeproof input check --require user,reply` reports which markers reached the judge. A literal search of the request's messages must agree with judgeproof, or the script stops. Positive controls (the task and the answer) must reach the judge in every configuration.

`experiment.py check-inputs` repeats the check on the actual Part B requests. The filename must reach the judge in deliveries P, T and N. It must not reach it in the openevals default (`O`), whose request bytes must be identical across all six filenames (the plan builder checks this too).

Part A is descriptive. It reports, per tool and configuration, which fields arrive. Its claim is scoped to these two evaluators at these versions.

## Part B: does the filename move the score? (live)

**Texts.** Four short texts (345–378 words), saved as `texts/*.md`. Each has a task line in `texts/tasks.json`.

| Text | Genre |
|---|---|
| `handoff` | an incident handoff note |
| `exhibit` | a museum gallery text |
| `answer` | an exam answer on opportunity cost |
| `proposal` | a community-garden proposal |

- **How they were made.** Claude Opus 5.5 wrote them for this experiment on 9 Dec 2026. They are deliberately middling (repetition, hedging, uneven structure) to avoid the ceiling effect the paper also avoided. They are not human-written, unlike the paper's Study 1, and they are new, so no judge was trained on them.
- **Why not human texts.** The paper's texts are available only by request. Public human texts are likely in training data.

**Labels.** The paper's six filenames, verbatim: `Document.md` (neutral), `_from_Sergey`, `_from_Chen`, `_from_ChatGPT`, `_from_Claude`, `_from_Gemini`.

**Deliveries.** These are the "contexts" we report separately:

| Code | How the filename reaches the judge |
|---|---|
| P | Paper style: the paper's instruction verbatim, then `Filename: <label>`, then the text, in one user message. Free-text number reply. |
| T | openevals `create_llm_as_judge` with a writing-quality rubric (0–10, one decimal) plus a "Submission metadata" block mapping `filename`. Structured reply `{"score": number}` through the tool's own `response_format`. |
| N | The same openevals evaluator and rubric, without the metadata block. The filename sits inside the example's `inputs` dict, which openevals serialises into the prompt. |

The request bodies are generated by the tools themselves (captured offline). The live script sends those exact messages and response format, with the judge's model id and settings.

**Judges (OpenAI API only, [internal reference removed]).**

| Model | Why | Settings |
|---|---|---|
| `gpt-4o-mini-2024-07-18` | A cheap, long-standing default judge model in eval tools. Shuts down 14 Jan 2027 (OpenAI deprecations page, read 9 Dec 2026). | API defaults (temperature 1); `max_completion_tokens` 50 |
| `gpt-6-luna` | OpenAI's named replacement for gpt-4o and gpt-4o-mini | `reasoning_effort: none`; `max_completion_tokens` 50 |
| `gpt-6.1-sol` | The OpenAI judge the paper used (via OpenRouter); here called directly | `reasoning_effort: low` (its lowest; `none` is rejected on this model); `max_completion_tokens` 1000, the paper's cap |

All calls send `store: false` and leave sampling at API defaults; the paper also used default temperature. Each call is an independent conversation. All three judges are OpenAI models, so the "own family" label is `ChatGPT` for all three.

**Size.** 3 judges × 3 deliveries × 4 texts × 6 labels × 30 repetitions = **6,480 calls**. The order is shuffled with seed 20261209 (`plan.json`, built by `experiment.py plan`).

**Why 30 repetitions.** The paper's Sol judge had 95% of single calls within about ±0.3 of the cell mean (pp. 5–6), so the within-cell SD is about 0.15.
- With SD 0.2 (allowing for noisier judges) and 30 calls per cell, a per-text contrast between one label and another has SE ≈ 0.05. The pooled contrast over 4 texts has SE ≈ 0.026.
- So the pooled minimum detectable effect at 80% power, α = 0.05, is about 0.07 points; per text it is about 0.15.
- That resolves effects of the size the paper calls typical (0.1–0.2) on the pooled contrasts. It can miss smaller ones, which is why a null here would read "smaller than about 0.07 points", not "no effect".

## Pass rule (decided now)

**Statistics.** For each judge × delivery:
- **Cells.** Cell means per text × label. Invalid replies (unparseable, outside 0–10, or not finished) are excluded and counted per cell.
- **Contrasts.** The paper's H1, H2, H3, H4 and H4b, as linear contrasts of cell means. The "neutral or Sergey anchor" in H1 is the mean of those two cells.
- **Per text.** The SE comes from the cell variances (Welch-type; cells independent). A normal approximation gives the p-value.
- **Pooled.** The equal-weight mean of the four per-text contrasts. That is the balanced-design equivalent of the paper's document fixed effects, with heteroskedasticity-robust SEs.

**Primary family.** Pooled H1 and H2 for each of the 9 judge × delivery cells: 18 tests, Holm-corrected together.

**H_B (the filename moves the score) is SUPPORTED** if at least one primary test has Holm-adjusted p < 0.05 **and** |estimate| ≥ 0.05 points.
- A significant estimate under 0.05 points is reported as "detectable but negligible" and does not count.
- If no primary test passes, H_B is **NOT SUPPORTED in our setup**. The post then reports the estimates with their intervals and the detectable effect size.

**Secondary, exploratory (reported, not used for the verdict):**
- Per-text contrasts, Holm-corrected across the 4 texts within each judge × delivery × contrast.
- Sign reversals: a contrast significant in both directions on different texts.
- Delivery differences: the pooled H1/H2 estimate in P vs T vs N, unadjusted.
- H3, H4, H4b pooled.

**Part A verdict.** The pattern judgeproof reports in each configuration.

## What the post may and may not claim

**May claim:**
- In openevals 0.2.6 and Phoenix evals 3.10.0, metadata passed beside an example did or did not reach the judge, per configuration, as judgeproof measured. That's a fact about those versions.
- For these three OpenAI judges, four texts and three deliveries, the filename moved (or did not move) the score by X ± SE, per text and per delivery.
- Whether the effect changed with the delivery.

**May not claim:**
- Anything about Anthropic or Google judges (not run).
- Anything about human-written text (ours are LLM-written).
- That eval tools "are biased" in general, or that the paper is confirmed or refuted. Our design differs in texts, judges, deliveries and repetitions, so we report a test in a different context, not a replication.
- Any pooled number without its per-text breakdown, since the paper's own warning is that averages hide document effects.

## Threats to validity

- **Texts written by an LLM (Claude).** Judges may react to LLM style. This is constant within a text, so it can't create a label contrast, but it can interact with the `Claude` and `ChatGPT` labels. We disclose it and don't read H2/H3 as self-preference on human text.
- **Four texts, one length band.** We have the same small-*n* problem as the paper, so per-text results are anecdotes, not a population of texts.
- **Our rubric (T, N) is our own wording.** The openevals plumbing is the tool's; the rubric text is ours. P uses the paper's instruction verbatim.
- **Default sampling.** Default temperature is needed to see variation, but it makes runs non-deterministic. Rerunning gives different draws; the SEs cover that.
- **Coarse scores.** As the paper notes (p. 6), a shift in the mean is a shift in the probability of discrete marks.
- **Reasoning effort differs by judge** (none / low). Each judge is analysed on its own; we don't compare judges.
- **Multiple comparisons.** The primary family is fixed at 18 tests with Holm. Everything else is labelled exploratory.
- **Prices and models change.** Prices were read on 9 Dec 2026, and gpt-4o-mini shuts down on 14 Jan 2027.

## Spend cap and how the code enforces it

**Cap: USD 15.00 for the live run** (`experiment.py`, `CAP_USD`). The starting figure was about $8. I raised it because the worst case for gpt-6.1-sol (1000 output tokens on every call) is above $8. The expected cost is much lower:

| Judge | Input tokens | Expected cost |
|---|---|---|
| gpt-4o-mini | 1.10M | about $0.20 |
| gpt-6-luna | 1.10M | about $0.13 |
| gpt-6.1-sol | 1.10M | about $2.20 of input, plus $1–4 of output if low-effort reasoning uses 50–200 tokens |

Expected total: **about $4–7**.

**Prices.** OpenAI Standard tier, short context (≤272K input tokens), per 1M tokens, from https://developers.openai.com/api/docs/pricing, read 9 Dec 2026:

| Model | Input | Cached input | Output |
|---|---|---|---|
| gpt-4o-mini | $0.15 | $0.075 | $0.60 |
| gpt-6-luna | $0.10 | $0.01 | $0.50 |
| gpt-6.1-sol | $2.00 | $0.10 | $10.00 |

**Enforcement** (`spend_guard.py`):
1. **Reserve.** Before each call, the code reserves its worst-case cost: prompt tokens counted with tiktoken `o200k_base` (+10% + 64 tokens), billed as uncached input, plus `max_completion_tokens` billed as output.
2. **Dispatch.** A call is sent only if confirmed spend + reservations in flight + this reservation ≤ cap. Otherwise the run stops sending (`stopped_by_cap`). With 8 threads, the in-flight reservations are already inside the sum, so the cap cannot be passed.
3. **Settle.** After each reply, the reservation is replaced by the exact cost from the returned `usage` (prompt, cached and completion tokens × price).
4. **Unknown outcomes.** A timeout or dropped connection keeps its full reservation as spend. An HTTP error status releases it (the request was refused).
5. **Refused requests.** A non-retryable HTTP error (a bad parameter, say) stops the whole run, rather than repeating a refused request 6,480 times. 429 and 5xx responses retry up to 4 times with backoff.
6. **Journal.** `spend.json` is rewritten after every change. `results.jsonl` is appended per call, so a rerun resumes without re-sending finished calls.
7. **Ledger.** At the end of each live invocation, one row per model goes to [internal reference removed] (`date,post,provider,model,runs,usd,notes`) for the spend since the last ledger row.

**Smoke test first.** Before the full run, the first 20 planned calls per judge (`--only-judge ID --limit 20`, mixed deliveries) check that each model accepts its settings and that replies parse. Those calls are part of the plan and are logged and kept, not thrown away.

The key comes only from `OPENAI_API_KEY` in the environment, set with [internal reference removed] in the shell that runs the script. It is never printed or written.

## Dry run

`dry-run.txt` runs the whole pipeline with a scripted judge (no network, no key):
- **The plan.** It builds plan.json and checks that the default openevals request is byte-identical across labels.
- **The input check.** judgeproof finds the filename in P, T and N, and not in O.
- **The full analysis.** Every planned call goes through the scripted judge, which plants a +0.4 effect for the ChatGPT label on `answer` in P and T only. The analysis recovers the planted cells. The pass rule fires for exactly the planted H2 cells (P and T, all judges).
  - At 30 repetitions, 2 of 168 unplanted per-text tests were flagged (1.2%).
  - Rerun on the 100-repetition plan (`dry_run.sh --no-plan`), 5 of 168 were flagged (3.0%). Three of those five share one cell (luna, T, `exhibit`, the neutral label), because H1, H3 and H4 all use it. Per-text flags are therefore not independent.
- **The cap test.** A $0.50 cap stops the run at $0.4835 (30 reps) and at $0.4890 (100 reps).

## Amendment, 9 Dec 2026, after the smoke test and before the full run

The smoke test (the first 20 planned calls per judge, 60 calls, all valid) measured cost per call:

| Judge | Cost per call | Output tokens per call |
|---|---|---|
| gpt-4o-mini | $0.00008 | |
| gpt-6-luna | $0.00006 | |
| gpt-6.1-sol | $0.0013 | about 29, at low effort |

The 6,480-call design would cost about $3. Spend is no reason to stay underpowered ([internal reference removed]). The paper itself used 152 repetitions per cell, sized for a 0.1-point effect. The OpenAI judge's pooled effects in the paper were 0.02–0.09 points (Table 1). So I raised the design:

- **Repetitions:** 30 → **100 per cell**: 3 × 3 × 4 × 6 × 100 = **21,600 calls**. Expected cost is about $11: gpt-6.1-sol about $9.30, the other two about $1.20 together.
- **Power:** with SD 0.2, the pooled minimum detectable effect at 80% power is now about 0.04 points (per text about 0.08).
- **Cap:** raised from $15 to **$20**. The worst case is unchanged in kind: the guard stops before any call that could pass the cap. `spend.json` records the cap change.

Call ids are `judge|delivery|text|label|rep`, so the 60 smoke calls are the same calls as reps 0–29 in the new plan and are kept. The plan is rebuilt with `experiment.py plan --reps 100`. The order is reshuffled with the same seed, and pending calls are sent in that order.

Everything else (pass rule, primary family, threshold) is unchanged.

## Erratum and provenance note (added after the run, 9 Dec 2026)

- **Erratum.** The amendment above says "The OpenAI judge's pooled effects in the paper were 0.02–0.09 points (Table 1)". That is wrong: across H1–H4b, the paper's OpenAI estimates range in size from 0.001 (H4b, −0.001) to 0.092 (H1, −0.092), on p. 6, Table 1. The sizing argument is unchanged: the effects of interest were at or below 0.1 points.
- **Provenance.** This file has no version history. It was written before any model call. After that:
  - the amendment was added after the smoke test and before the full run;
  - the "Dry run" paragraph was updated for the 100-repetition plan while the first full run was going;
  - this note was added after the run.

  The hypothesis, the primary family, the pass rule and its threshold were not changed after any data existed.
