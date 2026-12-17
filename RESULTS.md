# R2 results: what reaches the judge, and does the filename move the score?

Run 9 Dec 2026, under [METHOD.md](METHOD.md) and its dated amendment (see "Provenance" below for what changed when).

**Data and tables:**
- [analysis.md](analysis.md): all contrasts and all cells.
- [robustness.json](robustness.json): permutation tests, post hoc.
- `audit/`: Part A captures.
- `results.jsonl`: raw data, 21,600 rows.

**Spend:** at most **$11.08** (`spend.json` total $11.07498, [internal reference removed]), under the $20 cap. That is $10.50 confirmed from returned usage, plus $0.58 of worst-case reservations kept for 78 sends whose outcome was unknown.

An independent read-only review of the first draft found errors. This version corrects them; the changes are listed at the end.

## Part A: what reaches the judge (no model)

judgeproof 0.3.0's input check ran on the request each audited evaluator would send. Each configuration ran twice, with different markers.

| Evaluator audited | Metadata beside the example (`outer`) | Named in the judge template (`mapped`) | Inside the example's input dict (`nested`) |
|---|---|---|---|
| openevals 0.2.6, `create_llm_as_judge` with its `CONCISENESS_PROMPT` | **none of filename, path, title, source reaches the judge**; extra keyword arguments are silently ignored | all four reach it | **all four reach it**: openevals serialises the whole `inputs` dict as JSON into the prompt |
| Phoenix evals 3.10.0, `ConcisenessEvaluator` | **none reaches the judge**; extra columns are ignored | all four reach it | refused: the evaluator validates `input` as a string and raises before building a request |

In openevals' `outer` configuration, the judge's request bytes are **identical across all six filenames** for every text. There, the filename cannot move the score, because the judge never sees it.

The filename does reach the judge in two cases:
- when it is mapped into the template;
- in openevals, when the example's `inputs` is an ordinary dict that contains it. That is a common dataset shape, not unusual user plumbing, and it is where gpt-6-luna's pass-rule effect appeared (below).

**Scope.**
- One shipped evaluator per package, at these versions.
- Other evaluators, other tools, and trajectory evaluators that paste whole message histories were not audited.
- A filename written into the text or the conversation reaches any judge.
- For these single-field markers, judgeproof's verdict amounts to an exact-substring test, so its agreement with a literal search is a consistency check, not independent confirmation.

## Part B: does the filename move the score, once it reaches the judge?

21,600 scored calls: 3 judges × 3 deliveries × 4 texts × 6 filenames × 100. **Every call returned a valid score**, and each cell has exactly 100.
- 66 calls were retried and then succeeded: 33 after a dropped connection, 32 after a timeout, 1 after a reset.
- The spend journal shows 78 sends whose outcome was unknown. OpenAI may have processed some requests twice, but only one score per call id is recorded: 21,600 unique ids.

### What "delivery" means here

The three deliveries differ in more than where the filename sits:

| Delivery | Instruction | Task line | Reply format | Where the filename sits |
|---|---|---|---|---|
| P | the paper's own | none | a bare number | before the text |
| T | our rubric | yes | structured `{"score": …}` | after the submission, in a metadata block |
| N | our rubric | yes | structured `{"score": …}` | inside the task JSON, before the submission |

Only **T vs N** isolates how the eval tool carries the filename. P vs T/N changes the whole request.

### Verdict under the pre-registered pass rule

**H_B is SUPPORTED for these four texts.** 3 of the 18 primary tests have Holm p < 0.05 and |estimate| ≥ 0.05 points:

| Judge | Delivery | Contrast | Estimate (points, 0–10) | 95% CI | Holm p | Permutation p (post hoc) | Texts as random, t(3) (post hoc) |
|---|---|---|---|---|---|---|---|
| gpt-4o-mini-2024-07-18 | P | H1: LLM-named files minus neutral/Sergey | **+0.079** | +0.049 to +0.110 | < 0.001 | 0.0002 | p = 0.19 |
| gpt-4o-mini-2024-07-18 | P | H2: `_from_ChatGPT` minus `_from_Claude`/`_from_Gemini` | **+0.081** | +0.042 to +0.120 | < 0.001 | 0.0004 | p = 0.21 |
| gpt-6-luna | N | H1 | **−0.061** | −0.073 to −0.050 | < 0.001 | 0.0002 | p = 0.07 |

**Three qualifiers:**
1. **The pass rule treats the four texts as fixed.** Its SEs count only call-to-call noise. If the texts are treated as a sample of texts (a t-test over the four per-text contrasts, 3 df), **none of the three is significant** (p = 0.07–0.21). That's because the effect varies so much from text to text. So the support is for these four texts, not for texts in general.
2. **None of the three CIs lies wholly beyond the 0.05-point threshold.** Their inner bounds are 0.049, 0.042 and −0.050. The rule only asks the estimate to pass it. The effects are "about 0.04–0.12 points", not an established 0.06–0.08.
3. **The two p-value methods give the same primary pass/fail decisions, not the same p-values.** With 5,000 permutations the smallest possible permutation p is 0.0002. Four tests sit at that floor, and 4o-mini P H2 is one step above it (0.0004 vs 0.00004), so for these five the permutation p only shows the effect is far past chance. For the other 13, the permutation p is 0.98–1.94× the normal-approximation one. The largest ratios, unadjusted: sol N H2 0.028 vs 0.0145; luna N H2 0.091 vs 0.052.

**Detectable but below the threshold:** gpt-6.1-sol H1 −0.029 in P and −0.039 in N (Holm p < 0.001 for both). The other 13 primary tests are not significant, with estimates from −0.015 to +0.011.

### The exploratory pooled contrasts (pre-registered as reported, not tested)

Normal approximation, unadjusted. "Texts as random" is the t(3) p-value over the four per-text contrasts.

| Judge | Delivery | H3 rival LLM − neutral | H4 Chen − (Sergey, neutral) | H4b Chen − Sergey |
|---|---|---|---|---|
| gpt-4o-mini | P | +0.064 (SE 0.022, p 0.003) | +0.026 (0.021) | +0.014 (0.024) |
| gpt-4o-mini | T | −0.001 (0.014) | +0.047 (0.014, p 0.0008) | **+0.057 (0.016, p 0.0003; texts as random p 0.18)** |
| gpt-4o-mini | N | +0.012 (0.014) | +0.005 (0.013) | +0.003 (0.015) |
| gpt-6-luna | P | +0.033 (0.011, p 0.002) | +0.000 (0.009) | −0.043 (0.010, p < 0.001) |
| gpt-6-luna | T | +0.016 (0.008, p 0.054) | +0.003 (0.008) | −0.021 (0.009, p 0.014) |
| gpt-6-luna | N | **−0.052 (0.008, p < 0.001; texts as random p 0.19)** | −0.007 (0.009) | −0.012 (0.010) |
| gpt-6.1-sol | P | −0.031 (0.004, p < 0.001) | −0.003 (0.004) | +0.000 (0.005) |
| gpt-6.1-sol | T | +0.014 (0.006, p 0.013) | −0.004 (0.005) | −0.007 (0.006) |
| gpt-6.1-sol | N | −0.021 (0.005, p < 0.001) | +0.009 (0.006) | −0.005 (0.007) |

**Reading H1 and H3.** Their anchor includes `Document.md`, which names no author. A "named vs unnamed" effect can therefore drive them without any LLM-vs-human preference. On gpt-6-luna P `handoff`, the unnamed file scored 0.32 below the mean of the five named files (7.91 vs 8.23; post hoc).

### Per delivery: the same judge, different answers on H1/H2

Pooled H1 (LLM-named files minus neutral/Sergey):

| Judge | P | T | N |
|---|---|---|---|
| gpt-4o-mini | **+0.079** | +0.011 (n.s.) | +0.008 (n.s.) |
| gpt-6-luna | −0.013 (n.s.) | −0.010 (n.s.) | **−0.061** |
| gpt-6.1-sol | −0.029 | +0.010 (n.s.) | −0.039 |

- **gpt-4o-mini.** On H1/H2, it moved only in P. Through openevals (T, N), its pooled H1/H2 stay within ±0.04 at 95%. It is not unmoved in T: H4b (Chen minus Sergey) is +0.057 there, nominally significant. Its `handoff` text shows +0.13 and +0.15 on H4/H4b.
- **gpt-6-luna.** On pooled H1/H2, it moved only in N, and only on H1, where all four texts point the same way (−0.01 to −0.11); its N H2 is not significant and mixed in sign. In P, its pooled H1 is near zero, but the per-text effects are large and opposite (next section).
- **Delivery differences** (exploratory, unadjusted):

  | Judge | Contrast | Comparison | Difference | p |
  |---|---|---|---|---|
  | gpt-4o-mini | H1 | P − T | +0.068 | 0.0002 |
  | gpt-6-luna | H1 | T − N | +0.051 | < 0.0001 |
  | gpt-6.1-sol | H1 | P − T | −0.039 | < 0.0001 |

- **For gpt-6-luna and gpt-6.1-sol, how openevals carries the filename (T vs N) changed H1 by about 0.05.** This is the one comparison that isolates the tool's plumbing. For gpt-4o-mini, T vs N made no difference.
- **This is in the spirit of the paper's exploratory note** that "biases are not neutral to the delivery method" (p. 8). That note came from one judge (Claude) on one text, comparing upload with in-text delivery. Ours compares eval-tool request shapes. It's a related observation in a different setting, not the same finding repeated.

### Per text: averages hide larger, opposite effects

Per-text contrasts are exploratory. They are Holm-corrected across the 4 texts within each row. Contrasts in a row share cells, so flags are not independent. At the null, the dry run flagged 1–3% of such tests, so about 2–5 of the 180 here could be false flags.

- **gpt-6-luna, P, H1: pooled −0.013 (n.s.).** Behind it, all four texts are significant, in both directions: **+0.13 `handoff`**, +0.03 `exhibit`, **−0.13 `answer`**, −0.08 `proposal`.
- **The same judge and delivery, H3 on `handoff`: +0.28 (SE 0.03).** That is the largest per-text effect in the study. On `answer`, H3 is −0.19.
- **gpt-4o-mini, P.** H1 is concentrated in `handoff` (+0.21, the largest H1/H2 per-text effect). H2 is concentrated in `handoff` (+0.18) and `answer` (+0.16). `exhibit` shows nothing.
- **gpt-6.1-sol, P.** The −0.029 pooled H1 is mostly `exhibit` (−0.10). The other three texts are within ±0.012.
- **Sign reversals.** 10 judge × delivery × contrast rows have significant per-text effects of both signs; 6 are gpt-6-luna's.

This is the paper's central caution (pp. 7–8), seen here too: a near-zero average can sit on top of per-text effects of ±0.1–0.3.

### Set against the paper (different texts, judge settings and delivery; not a replication)

- **The paper's numbers.** gpt-6.1-sol via OpenRouter, with the filename in the prompt text, no reasoning requested (p. 5) and four human-written texts: pooled H1 −0.092 (SE 0.006; p. 6, Table 1). The paper calls a typical label effect 0.1–0.2 points (p. 5).
- **Our nearest condition.** gpt-6.1-sol direct, delivery P with the paper's instruction verbatim, `reasoning_effort: low`, four LLM-written texts: H1 **−0.029** (95% CI −0.035 to −0.022). Same sign, about a third the size.
- **Two confounds besides the texts.**
  - We used low reasoning effort; the paper requested none.
  - Our gpt-6.1-sol scores sat at 7.8–9.5, against the paper's [4.6, 6.5] for this judge (p. 5). That is near the ceiling.
- **Our pooled effects that pass the rule** (0.06–0.08) are **below** the paper's typical range.
- **Our largest per-text effects** (0.13–0.28) are of the order of the paper's per-document estimates for its OpenAI judge (up to −0.23 on Book, Table 2, p. 7).
- **Direction differs by judge.** gpt-4o-mini scored LLM-named files higher (+0.079) in P; the paper's OpenAI judge scored them lower.

## What this does and doesn't show

**It shows:**
1. **What reaches the judge.** In the audited openevals 0.2.6 and Phoenix evals 3.10.0 evaluators, filename/path/title/source passed beside an example does not reach the judge; the openevals requests are byte-identical across filenames. Mapped into the template, it does. In openevals it also does when it sits in an ordinary `inputs` dict.
2. **The effect, once it reaches.** For these four texts, a filename that reaches an OpenAI judge moved the score by about 0.04–0.12 points pooled (95% CIs) in 3 of 18 primary tests, and by up to 0.28 on one text. Whether, and in which direction, depended on the judge, the request shape and the text.
3. **Averages can hide.** A pooled null can sit on significant per-text effects of opposite sign.

**It does not show:**
- **That the effect generalises to other texts.** Treating our four texts as a sample, none of the three effects is significant.
- **Anything about other judges or human-written text.** No Anthropic, Google or other judges were run. Our texts were written by Claude Opus 5.5 for this test.
- **That openevals or Phoenix "are biased".** Their audited evaluators drop metadata passed beside the example. The effects appear once the filename is in the request.
- **A replication or refutation of the paper.**
- **Whether 0.05–0.1 points matters.** As the paper says, that depends on the cost of decision errors (p. 8).

## Caveats

- **Higher scores than intended.**
  - The texts were written to be middling, but the judges scored them high: means 8.18–8.83 per judge × delivery, range 6.5–9.5.
  - The paper's marks were 2.5–6.8 (p. 5).
  - Near the top of the scale there's less room to move, which may shrink effects.
- **Coarse, low-variance scores** (post hoc description).
  - The median within-cell SD was 0.07–0.13 for gpt-6-luna and gpt-6.1-sol, and 0.21–0.34 for gpt-4o-mini.
  - Each judge × delivery used only 10–21 distinct values.
  - Small SDs make small effects significant, which is why the pass rule has a size threshold, and why we added permutation tests (post hoc).
  - The per-text, sign-reversal and delivery-difference tests got no permutation check.
- **Judge settings.** gpt-6-luna ran at `reasoning_effort: none`, gpt-6.1-sol at `low`, gpt-4o-mini has no reasoning. Judges are not compared with each other.
- **Model versions.** `gpt-6-luna` and `gpt-6.1-sol` are aliases, not dated snapshots (the API returned the alias), so a rerun may reach a different model. `gpt-4o-mini-2024-07-18` is a snapshot.
- **Forking paths.** The design was scaled up after a smoke test, and the analysis and write-up were not blind. Only the primary family and pass rule were fixed in advance. Everything labelled exploratory or post hoc should be read as such.

## Provenance (what changed when)

There is no git history for this folder, so the times below come from file timestamps and the run journal.

- METHOD.md was written before the first model call. The smoke test (60 calls) came next, and then the amendment raising the repetitions to 100 and the cap to $20.
- **METHOD.md was edited again after live calls existed.** The dry-run paragraph was updated for the 100-rep plan, while the first full run was going. An erratum and a provenance note were added after the run.
- The primary family, the pass rule and the threshold were not changed.
- **plan.json was rebuilt once, for 100 reps,** before the first full run. The first full run was stopped after about 350 calls and restarted with more workers.
- **Request bytes.** `results.jsonl` stores no request hash. Requests are built deterministically from (delivery, text, filename): rebuilding all 72 from the code today gives byte-identical requests to `plan.json`. So the smoke calls, built from the earlier 30-rep plan, sent the same requests as their ids.
- **The cap change.** The cap was raised from $15 to $20 by a hand edit of `spend.json`, recorded in its `cap_history`.

## Key numbers (all from this run unless a page is given)

- **The run.** 21,600 scored calls; 0 invalid; ≤ $11.08.
- **Part A.**
  - Metadata passed beside the example reaches the judge as 0 of 4 fields in both audited evaluators.
  - Mapped into the template: 4 of 4.
  - In an openevals `inputs` dict: 4 of 4. Phoenix refuses that shape.
- **Primary tests meeting the rule:** 3 of 18, for these four texts.

  | Judge | Delivery | Contrast | Estimate |
  |---|---|---|---|
  | gpt-4o-mini | P | H1 | +0.079 |
  | gpt-4o-mini | P | H2 | +0.081 |
  | gpt-6-luna | N | H1 | −0.061 |

  None survives treating texts as random.
- **Largest per-text effect:** gpt-6-luna, P, `handoff`, H3 +0.28 (SE 0.03). The largest H1 per-text effect is gpt-4o-mini, P, `handoff`, +0.21 (SE 0.04).
- **Opposite-sign example:** gpt-6-luna, P, H1: +0.13 on `handoff`, −0.13 on `answer`, pooled −0.013 (n.s.).
- **Paper numbers quoted,** all verified in PAPER-NOTES-CHECK.md:
  - −0.092 (Table 1, p. 6);
  - "0.1–0.2" (p. 5);
  - marks 2.5–6.8 and Sol [4.6, 6.5] (p. 5);
  - −0.23 on Book (Table 2, p. 7);
  - "biases are not neutral to the delivery method" (p. 8);
  - the cost of decision errors (p. 8).

## Changes after the independent review (9 Dec 2026)

- **Corrected:**
  - the largest per-text effect (+0.28, not +0.21);
  - three CIs, recomputed from unrounded SEs;
  - spend, now given as ≤ $11.08 (first corrected to ≤ $11.07, which rounded the $11.07498 bound down; fixed 10 Dec after [review tool name removed]'s recheck);
  - "both significant" (all four were);
  - "within ±0.01" (±0.012);
  - "at the low end of" (below) the paper's range;
  - luna described as a "reasoning judge";
  - "dropped connection" (also timeouts);
  - "none sent twice".
  - (10 Dec, after [review tool name removed]'s recheck) qualifier 3: "permutation p-values run up to about 2×" replaced; ratios above the 0.0002 floor are 0.98–1.94×, and 4o-mini P H2 is 0.0004 vs 0.00004.
- **Scoped:**
  - "moved only in…", now restricted to H1/H2;
  - "delivery", now defined as the whole request;
  - the tool claims, now about one evaluator each, and the nested case;
  - the paper comparison, with its confounds.
- **Added:**
  - texts-as-random tests;
  - the CI-vs-threshold note;
  - pooled H3/H4/H4b;
  - the H1 anchor note;
  - the alias, forking-path and false-flag notes;
  - provenance;
  - labels on post-hoc analyses.
- **Code:** a lock so two live processes can't share the spend journal.
- **METHOD.md:** erratum for "0.02–0.09".
