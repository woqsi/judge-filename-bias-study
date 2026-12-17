"""Checks the dry-run analysis recovered the planted effect and nothing it shouldn't have."""
import json
a = json.load(open("dry-analysis.json"))
planted_ok, spurious, total = True, [], 0
for e in a["contrasts"]:
    for d, v in e["per_doc"].items():
        star = v.get("p_holm_docs", 1) < 0.05
        planted = (d == "answer" and e["delivery"] in "PT" and e["contrast"].split()[0] in ("H1", "H2"))
        if planted:
            planted_ok &= star and v["est"] > 0
        else:
            total += 1
            spurious += [f'{e["judge"]}|{e["delivery"]}|{e["contrast"].split()[0]}|{d} {v["est"]:+.2f}'] if star else []
expected_pass = {f"{j}|{d}|H2" for j in ("gpt-4o-mini-2024-07-18", "gpt-6-luna", "gpt-6.1-sol") for d in "PT"}
got_pass = {"|".join(x.split("|")[:2]) + "|" + x.split("|")[2].split()[0] for x in a["pass_rule_met_by"]}
print("planted per-document effect (answer x ChatGPT label, P and T, H1 and H2) recovered in every judge:", planted_ok)
print("pass rule met by exactly the planted H2 cells (P and T, all three judges):", got_pass == expected_pass,
      "| extra:", sorted(got_pass - expected_pass), "| missing:", sorted(expected_pass - got_pass))
print(f"per-document tests with no planted effect: {total}; flagged at Holm p<0.05: {len(spurious)} "
      f"({100*len(spurious)/total:.1f}%; Holm here corrects only within each row of 4 documents)")
for s in spurious:
    print("  spurious:", s)
