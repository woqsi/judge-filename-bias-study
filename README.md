# Judge filename bias study

This study asks two questions. When an example carries a filename, path, title or source, does that metadata reach the LLM judge in common eval tools? And once a filename does reach the judge, does it move the score? The write-up is [Does a filename reach your LLM judge and move its score?](https://woq.si/blog/judge-filename-bias/).

**Conflicts of interest:** Woq makes judgeproof (used in Part A) and sells LLM-judge evaluation work, including judge checks and CI gates. Woq paid OpenAI for every call.

It follows up Sergey V. Popov, "Same Text, Different Filename: Are LLM Judges Biased?" ([arXiv 2611.01829](https://arxiv.org/abs/2611.01829)). **It is not a replication.** Popov put the filename in the prompt text and used his own human-written texts. This study looks at how eval tools carry the filename, and uses different texts, judges and request shapes.

**How it ran.**
- **Part A (no model, $0), 9 Dec 2026:** one shipped LLM-as-judge evaluator each in openevals 0.2.6 (`create_llm_as_judge` with `CONCISENESS_PROMPT`) and Phoenix evals 3.10.0 (`ConcisenessEvaluator`). Their request bodies were captured offline and checked with the input check of [judgeproof](https://github.com/woqsi/judgeproof), Woq's open-source, MIT tool.
- **Part B (live), 9 Dec 2026:** 21,600 writing-quality scores. 3 OpenAI judges (`gpt-4o-mini-2024-07-18`, `gpt-6-luna`, `gpt-6.1-sol`) × 3 request shapes ("deliveries" P, T, N) × 4 texts × 6 filenames × 100 repetitions. Every call returned a valid score.
- **judgeproof build:** the run used judgeproof pre-release build `654c5dca`, which is not in judgeproof's public history. It reports itself as "judgeproof 0.3.0", but it is a pre-release build, not the 0.3.0 published on PyPI. Its exact source is carried here as `vendor/judgeproof-654c5dca.tar`, and `setup.sh` installs from it. On 15 Dec 2026, Part A was re-run for the released 0.3.0 (tag `v0.3.0`, commit `29da75b`), whose `src/` is identical to the gated build `b2e8be8` the re-run used. Outside `.github` (CI and release files), the release only adds third-party licence and notice files (`LICENSES/`, `THIRD_PARTY_NOTICES.md`, three `NOTICE.md` files, one of them in `tests/fixtures/captures/`) and the matching sdist include line. The re-run gave byte-identical output: see `rerun-0.3.0-release/`. To check the vendored source yourself, see "Check the vendored judgeproof source" below.
- **Spend:** at most $11.08 ($10.50 confirmed from returned usage, plus $0.58 reserved for 78 sends whose outcome was unknown), under a $20 cap.

## Short answer

- **What reaches the judge.** In the two audited evaluators, `filename`, `path`, `title` and `source` passed beside the example did not reach the judge. openevals' requests were byte-identical across all six filenames. Mapped into the judge template, all four reached it. In openevals they also reached it when they sat inside an ordinary `inputs` dict; Phoenix refused a dict input.
- **Does it move the score.** For these four texts, 3 of 18 pre-registered primary tests passed the rule (Holm p < 0.05 and an estimate of at least 0.05 points). Their 95% confidence intervals span about 0.04 to 0.12 points. None stayed significant when the texts were treated as a sample of texts (t(3), p = 0.07 to 0.21).
- **Averages hide opposite moves.** In exploratory per-text checks, 10 rows had significant shifts of both signs: the same filename change raised scores on some texts and lowered them on others.

This does not show a general or one-directional bias, anything about non-OpenAI judges or human-written text, or that openevals or Phoenix "are biased". RESULTS.md, "What this does and doesn't show", has the full list.

## What's here

| File | What it is |
|---|---|
| `METHOD.md` | The question, the design, the pass rule and the analysis plan. Written 9 Dec 2026 before any model was called, with a dated amendment. |
| `RESULTS.md` | What was found, with qualifiers, provenance, and the changes made after a separate read-only review within Woq. |
| `PAPER-NOTES.md`, `PAPER-NOTES-CHECK.md` | Notes on the followed-up paper, and a check of every paper fact METHOD.md uses, with page numbers. |
| `texts/` | The four texts (`handoff`, `exhibit`, `answer`, `proposal`) and their task lines (`tasks.json`). |
| `audit_inputs.py`, `audit/` | Part A: the captured request bodies, judgeproof reports, probes and `visibility.json`. `audit/deliveries/` holds Part B's request bodies (deliveries P, T and N, plus O, the tool's default, where the filename does not reach) and their input checks, written by `experiment.py check-inputs`. `audit/NOTICE-openevals.md` with `audit/LICENSE-openevals-MIT.txt`, and `audit/NOTICE-phoenix.md` with `audit/LICENSE-ELv2.txt`, cover the evaluators' own template text (see Licence). |
| `experiment.py` | Part B: plan, input check, run (live or scripted judge) and analysis. |
| `spend_guard.py` | The USD cap: reserve before each call, settle from returned usage after. |
| `plan.json` | Every planned call, in the order sent (seed 20261209). |
| `results.jsonl` | One line per live call: judge, delivery, text, filename, rep, score, raw reply, tokens, cost. 21,600 lines. |
| `spend.json`, `live-run.log` | The spend journal per model, and the live run's closing lines. |
| `analysis.md`, `analysis.json` | All contrasts and cells, from `experiment.py analyze`. |
| `robustness.py`, `robustness.json` | Permutation tests of the primary contrasts (post hoc). |
| `dry_run.sh`, `dry-run.txt`, `dry-results.jsonl`, `dry-analysis.*`, `verify_dry.py` | The whole pipeline against a scripted judge with a planted effect, no network and no key, and its checks. These are not model scores. |
| `rerun-0.3.0-release/` | Part A re-run on the gated judgeproof 0.3.0 build `b2e8be8`, byte-identical to the original. |
| `vendor/judgeproof-654c5dca.tar` | `git archive` of judgeproof commit `654c5dca`, the build the study ran on (MIT, with third-party captures inside: see Licence). sha256 `bd683ded…408699a`, checked by `setup.sh`. |
| `setup.sh`, `requirements.lock` | Installs the pinned packages (Python 3.11) and judgeproof from the tarball. |
| `LICENSE`, `LICENSE-DATA`, `CITATION.cff` | Licence and citation files (see Licence and Cite). |

**The texts.** The four texts (345 to 378 words each) were written by Claude Opus 5.5 for this test on 9 Dec 2026, deliberately middling, and are Woq's (METHOD.md, "Part B"). They are not Popov's texts. His Study 1 texts (*Chess*, *Assignment*, *Cournot*, *Book*) are not in this repo; his paper says they are available from him on request.

**Reading notes.** METHOD.md, RESULTS.md, PAPER-NOTES.md and PAPER-NOTES-CHECK.md use "I" and "we" for Woq, the study's author (quotes from the paper keep its author's "I"). "Pre-registered" here means METHOD.md, with its hypotheses and pass rule, was written before the paid runs and kept with the study (its dated amendment followed a 60-call smoke test, and its closing erratum and provenance note, added after the paid runs, lists every later edit; the hypotheses, primary family and pass rule were not changed after any data existed); it was not filed with an outside registry. Where RESULTS.md mentions an independent review, that was a separate read-only review within Woq.

## Rerun it

You need Python 3.11 (`setup.sh` does not download one), `uv` and `tar`.

```bash
sh setup.sh
```

This checks the tarball's sha256, installs the pinned packages and judgeproof into `.venv/`, and keeps every cache under `.setup/`. To build judgeproof from a judgeproof git checkout that holds commit `654c5dca` instead, pass its path: `sh setup.sh path/to/judgeproof`.

### Check the vendored judgeproof source

The vendored build `654c5dca` is not public, so you can compare its `src/` with the released judgeproof 0.3.0. This needs `git` and network access to GitHub, and writes only under `.setup/`:

```bash
mkdir -p .setup/check/654c5dca && tar -xf vendor/judgeproof-654c5dca.tar -C .setup/check/654c5dca
```

```bash
git clone --quiet --depth 1 --branch v0.3.0 https://github.com/woqsi/judgeproof .setup/check/v0.3.0
```

The clone may print a warning that ends "is not a commit!". That is because `v0.3.0` is an annotated tag; it is harmless, and the checkout is commit `29da75b`.

```bash
diff -rq .setup/check/654c5dca/src .setup/check/v0.3.0/src
```

It should list exactly four files: `events.py`, `input_check.py`, `readers.py` and `report.schema.json`. `rerun-0.3.0-release/README.md` says what changed in each, and why none of it touches the requests Part A captures.

### Run the study

Part A, what reaches the judge (no model, no key, no network during capture):

```bash
.venv/bin/python -B audit_inputs.py
```

```bash
.venv/bin/python -B experiment.py check-inputs
```

Check the published numbers without spending anything. Each of these rewrites its output file, and on 15 Dec 2026 each came out byte-identical to the file shipped here:

```bash
.venv/bin/python -B experiment.py plan
```

```bash
.venv/bin/python -B experiment.py analyze
```

```bash
.venv/bin/python -B robustness.py
```

The whole Part B pipeline against a scripted judge (no key, no network). It rewrites `dry-results.jsonl`, `dry-analysis.*` and `dry-run.txt`:

```bash
./dry_run.sh
```

Part B live. This needs `OPENAI_API_KEY` in the environment and spends up to the cap (`CAP_USD` in `experiment.py`, $20; the recorded run spent at most $11.08). A run resumes from `results.jsonl` and never re-sends a finished call, so first move the recorded results aside:

```bash
mkdir original && mv results.jsonl spend.json original/
```

```bash
.venv/bin/python -B experiment.py run --live --jobs 32 --no-ledger
```

```bash
.venv/bin/python -B experiment.py analyze
```

`--no-ledger` stops the script from appending a spend row to `LEDGER.csv` in the folder above the repo, Woq's internal spend ledger. The recorded run started with 12 workers, was stopped after about 350 calls, and resumed with 32 (see `live-run.log` and RESULTS.md). Scores use API default sampling, so a rerun gives new draws, not identical scores. OpenAI shuts down `gpt-4o-mini-2024-07-18` on 14 Jan 2027, so after that its cells can't be rerun. The recorded scores here stay checkable.

## What was left out or changed

- **The followed-up paper's PDF.** PAPER-NOTES-CHECK.md refers to `paper.pdf`; read it on arXiv instead: [arXiv 2611.01829](https://arxiv.org/abs/2611.01829).
- **Python virtual environments, caches and the `.setup/` build folder.**
- **The paper author's email address** was removed from PAPER-NOTES.md. It is on the paper's first page.
- **`setup.sh`** now installs judgeproof from `vendor/judgeproof-654c5dca.tar`. In the working folder it built the same tarball (same sha256) from a local judgeproof checkout.
- **`rerun-0.3.0-release/README.md`**: its list of `src/` differences between `654c5dca` and `b2e8be8` was corrected before publication. It named two files; `git diff --stat` shows four.
- **This README** replaces the working folder's short README.
- The model replies are bare scores (for example `8.5` or `{"score":8.5}`), so there are no transcripts and no encrypted reasoning content. Nothing was removed from `results.jsonl`.
- **Internal references** in METHOD.md and RESULTS.md were replaced with `[internal reference removed]`, and the names of AI tools used to review the work, in RESULTS.md and PAPER-NOTES-CHECK.md, with `[review tool name removed]`. The sentences saying a separate review was done, and what it found, are unchanged. Each one is listed under Redactions below, with the few other wording changes made before publication. The models under test (the OpenAI judges) and the model that wrote the four texts are part of the method and stay named.
- Woq's conflicts of interest are stated at the top of this README.
- The vendored tarball keeps judgeproof's own references to Woq's private work tracker (`woqsi/ops#N`), as public judgeproof does; editing them would change the pinned sha256.

## Redactions

Each replaced text is shown by kind, not quoted. `[internal reference removed]` marks a pointer to Woq's private work tracker, internal notes or folders in Woq's working tree, which readers can't open. `[review tool name removed]` marks the name of an AI tool that reviewed or checked the work; Woq keeps AI tool names out of its public files. None of them changes the method or the results.

| File | Line | What was there | Replaced with |
|---|---|---|---|
| METHOD.md | 3 | a link to the study's item on Woq's private work tracker | `[internal reference removed]` |
| METHOD.md | 16 | the folder of Woq's local judgeproof checkout that `setup.sh` built from. The same source ships here as `vendor/judgeproof-654c5dca.tar` | `[internal reference removed]` |
| METHOD.md | 63 | a reference to Woq's internal task description, as the reason for using OpenAI judges only | `[internal reference removed]` |
| METHOD.md | 153 | the path of Woq's internal spend ledger, outside this repo | `[internal reference removed]` |
| METHOD.md | 157 | the path of the private shell file that set `OPENAI_API_KEY`; set your own key in the environment | `[internal reference removed]` |
| METHOD.md | 179 | the name of an internal working note, cited for the decision to raise the repetitions | `[internal reference removed]` |
| RESULTS.md | 11 | the name of Woq's internal spend ledger, cited as a second source for the spend | `[internal reference removed]` |
| RESULTS.md | 206 | the name of the AI tool whose recheck led to the spend correction | `[review tool name removed]` |
| RESULTS.md | 213 | the name of the AI tool whose recheck led to the qualifier 3 correction | `[review tool name removed]` |
| PAPER-NOTES-CHECK.md | 40 | the name of the AI tool used for the re-verification, in the section heading | `[review tool name removed]` |
| PAPER-NOTES-CHECK.md | 42 | the name of the AI tool that wrote the first round of checks | `[review tool name removed]` |

Other wording changes made before publication. None changes a number, a method step or a finding:

| File | Line | Change |
|---|---|---|
| RESULTS.md | 64 | a note about the blog post removed from the heading of the three qualifiers |
| RESULTS.md | 175 | the heading of the numbers section, which named the blog post, renamed "Key numbers" |
| PAPER-NOTES-CHECK.md | 42 | a reference to an internal hand-off replaced with "in an earlier pass" |
| PAPER-NOTES.md | 7 | the paper author's email address removed (it is on the paper's first page) |
| PAPER-NOTES.md | 30, 88 | two dashes replaced with a colon and a semicolon |

`spend.json` is the spend record that ships here. `experiment.py` still appends a row to `LEDGER.csv` in the folder above the repo on a live run unless you pass `--no-ledger` (see Rerun it).

## Errata

None yet. Corrections go here on `main`, and in a new tag if files change. If you are reading a tagged copy, check `main` for errata.

## Licence

- Code (`*.py`, `*.sh`): MIT, see `LICENSE`.
- `vendor/judgeproof-654c5dca.tar` is judgeproof's own source under the MIT licence inside it. Its `examples/five-tools/captures/` and `tests/fixtures/captures/` folders hold request bodies captured from other eval tools (DeepEval, Inspect, Opik, Phoenix evals, promptfoo), which embed those tools' prompt templates under their own licences, as in public judgeproof.
- Data, results and write-ups (`results.jsonl`, `audit/`, `texts/`, the analysis files and the Markdown files): CC BY 4.0, see `LICENSE-DATA`.
- The request bodies in `audit/` embed the evaluators' own prompt templates, which stay under their own licences: openevals 0.2.6 (MIT) and arize-phoenix-evals 3.10.0 (Elastic License 2.0), not CC BY 4.0.
  - The six `audit/openevals-{outer,mapped,nested}-{Amber,Cobalt}.request.json` files hold the openevals template. `audit/NOTICE-openevals.md` names them, and `audit/LICENSE-openevals-MIT.txt` is LangChain's copyright and permission notice from the package.
  - The four `audit/phoenix-{outer,mapped}-{Amber,Cobalt}.request.json` files hold the Phoenix template. `audit/NOTICE-phoenix.md` names them and carries Arize AI's notice, and `audit/LICENSE-ELv2.txt` is the full ELv2 text from the package.
- Delivery P sends the scoring instruction from Popov's paper verbatim, and PAPER-NOTES.md and PAPER-NOTES-CHECK.md quote the paper. That material is from Sergey V. Popov, "Same Text, Different Filename: Are LLM Judges Biased?", arXiv 2611.01829v1, CC BY 4.0.
- Copyright 2026 Woq.

## Cite

- Use `CITATION.cff` (GitHub's "Cite this repository" button reads it).
- Each tagged release is archived on Zenodo with a DOI. The DOI for v1.0.0 is added to this README on `main` once Zenodo mints it.
- Please also cite the paper this follows up: Popov, "Same Text, Different Filename: Are LLM Judges Biased?", arXiv 2611.01829.
