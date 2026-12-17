#!/bin/sh
# Whole R2 pipeline with a scripted judge: no network, no key. Writes dry-run.txt.
# Pass --no-plan to reuse an existing plan.json (e.g. while a live run is reading it).
cd "$(dirname "$0")"
PY=".venv/bin/python -B"
{
echo "# R2 dry run ($(date '+%Y-%m-%d %H:%M %Z')): scripted judge, no network, no key"
echo
echo "## 1. Plan"
if [ "$1" != "--no-plan" ]; then $PY experiment.py plan; else echo "(reused plan.json, sha256 $(shasum -a 256 plan.json | cut -c1-16); $(python3 -c "import json;p=json.load(open('plan.json'));print(len(p['calls']),'calls,',p['reps'],'reps; default identical across labels:',all(p['default_delivery_identical_across_labels'].values()))"))"; fi
echo
echo "## 2. judgeproof input check per delivery"
$PY experiment.py check-inputs | tail -1
echo
echo "## 3. Full plan against the scripted judge"
echo "Planted effect: ChatGPT label +0.4 on 'answer' in deliveries P and T only; nothing else."
rm -f dry-results.jsonl dry-spend.json
$PY experiment.py run --fake --jobs 8
echo
echo "## 4. Cap test: same plan, cap USD 0.50 at the scripted judge's made-up prices"
mv dry-results.jsonl dry-results.full.jsonl; rm -f dry-spend.json
$PY experiment.py run --fake --cap 0.5 --jobs 8
python3 -c "
import json;s=json.load(open('dry-spend.json'));print('dry-spend.json: total_usd', round(float(s['total_usd']),4), '<= cap 0.50:', float(s['total_usd'])<=0.5, '; stopped_by_cap', s['stopped_by_cap'])"
mv dry-results.full.jsonl dry-results.jsonl; rm -f dry-spend.json
echo
echo "## 5. Analysis of the full dry run (head)"
$PY experiment.py analyze --results dry-results.jsonl | sed -n 1,30p
echo
echo "## 6. Checks on the dry-run analysis"
$PY verify_dry.py
} > dry-run.txt 2>&1
tail -6 dry-run.txt
