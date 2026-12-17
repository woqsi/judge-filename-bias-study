# Part A re-run on the gated judgeproof 0.3.0 build (15 Dec 2026)

**Why:** the original Part A ran on the pre-release judgeproof build `654c5dca` (`setup.sh`, `METHOD.md` L16). That build reports itself as "judgeproof 0.3.0", but it is a pre-release build, not the 0.3.0 published on PyPI. The commit is not in judgeproof's public history and never will be; its exact source is carried in this repo as `vendor/judgeproof-654c5dca.tar`. This re-run stands for the released 0.3.0 (tag `v0.3.0`, commit `29da75b`), whose `src/` is identical to the gated build `b2e8be8` the re-run used. Outside `.github` (CI and release files), the release only adds third-party licence and notice files (`LICENSES/`, `THIRD_PARTY_NOTICES.md`, three `NOTICE.md` files, one of them in `tests/fixtures/captures/`) and the matching sdist include line. The `src/` of `b2e8be8` differs from `654c5dca` in four files (`git diff --stat 654c5dca b2e8be8 -- src`):
- `src/judgeproof/readers.py` (+372, −3): the run readers report run data they read but didn't check;
- `src/judgeproof/report.schema.json` (+5): an optional `warnings` field in the JSON report;
- `src/judgeproof/input_check.py` (+7, −1): prints those warnings, and reports an unread run format as a plain error;
- `src/judgeproof/events.py` (+2): the `warnings` field on a run.

None of these changes how the audited evaluators build their requests, which is what Part A captures.

**What ran:** on 15 Dec 2026, a copy of this folder was run in a scratch directory:
- `setup.sh`, with `ref=b2e8be8` (the gated judgeproof 0.3.0 build, from a judgeproof checkout);
- `audit_inputs.py`, unchanged.

Offline, with sockets blocked by the script's own guard. $0.

**Result:** every file in `audit/` came out byte-identical to the original capture: request bodies, judgeproof reports, probes and `visibility.json`. `diff -rq` lists only `deliveries/`, which `audit_inputs.py` doesn't write: it is written by `experiment.py check-inputs`, which this re-run did not run. See `diff-vs-original.txt`. A later check on a build with the same tree outside `.github`, which also ran `experiment.py check-inputs`, reproduced `deliveries/` byte-identical as well. The `visibility.json` here is the re-run's output. Part A's findings therefore hold on the released 0.3.0, given the tree check above.

To compare the vendored source with the public release yourself, see "Check the vendored judgeproof source" in the top-level README.

`audit-run.json` is the re-run's record of which metadata fields reached the judge, per evaluator and configuration.
