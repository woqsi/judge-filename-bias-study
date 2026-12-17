"""Permutation check of the pooled primary contrasts: shuffle labels within each text (exact null of no
label effect), 5,000 shuffles, two-sided. Complements the normal-approximation p-values in analysis.md,
because scores are coarse and some cells have very small variance."""
import json, random
from experiment import DOCS, LABELS, SHORT, contrasts_for
rows = [json.loads(l) for l in open("results.jsonl")]
rng = random.Random(20261209)
out = []
for judge in sorted({r["judge"] for r in rows}):
    for delivery in "PTN":
        sub = [r for r in rows if r["judge"] == judge and r["delivery"] == delivery and r["status"] == "ok"]
        by_doc = {d: [(SHORT[r["label"]], r["score"]) for r in sub if r["doc"] == d] for d in DOCS}
        for name, w in contrasts_for(judge).items():
            if name.split()[0] not in ("H1", "H2"):
                continue
            def stat(groups):
                tot = 0.0
                for d, pairs in groups.items():
                    sums, ns = {}, {}
                    for lab, s in pairs:
                        sums[lab] = sums.get(lab, 0) + s; ns[lab] = ns.get(lab, 0) + 1
                    tot += sum(c * sums[lab] / ns[lab] for lab, c in w.items())
                return tot / len(groups)
            obs = stat(by_doc)
            labs = {d: [l for l, _ in p] for d, p in by_doc.items()}
            scores = {d: [s for _, s in p] for d, p in by_doc.items()}
            n_ext, N = 0, 5000
            for _ in range(N):
                g = {}
                for d in DOCS:
                    sc = scores[d][:]; rng.shuffle(sc); g[d] = list(zip(labs[d], sc))
                if abs(stat(g)) >= abs(obs) - 1e-12:
                    n_ext += 1
            out.append({"judge": judge, "delivery": delivery, "contrast": name.split()[0], "estimate": round(obs, 4),
                        "perm_p": (n_ext + 1) / (N + 1)})
            print(f"{judge:24s} {delivery} {name.split()[0]} est {obs:+.3f} permutation p {(n_ext + 1) / (N + 1):.4f}")
json.dump(out, open("robustness.json", "w"), indent=1)
