# Analysis of results.jsonl

Rows 21600, valid scores 21600, status counts {'ok': 21600}.

## Primary tests (pooled over 4 documents; Holm across the H1 and H2 family)

| judge | delivery | contrast | estimate | SE | p | p (Holm) | pass rule |
|---|---|---|---|---|---|---|---|
| gpt-4o-mini-2024-07-18 | P | H1 LLM labels - (neutral, Sergey) | +0.079 | 0.016 | 0.0000 | 0.0000 | MET |
| gpt-4o-mini-2024-07-18 | P | H2 own family (ChatGPT) - rival LLM labels | +0.081 | 0.020 | 0.0000 | 0.0006 | MET |
| gpt-4o-mini-2024-07-18 | T | H1 LLM labels - (neutral, Sergey) | +0.011 | 0.010 | 0.2692 | 1.0000 | - |
| gpt-4o-mini-2024-07-18 | T | H2 own family (ChatGPT) - rival LLM labels | +0.007 | 0.014 | 0.5918 | 1.0000 | - |
| gpt-4o-mini-2024-07-18 | N | H1 LLM labels - (neutral, Sergey) | +0.008 | 0.010 | 0.4195 | 1.0000 | - |
| gpt-4o-mini-2024-07-18 | N | H2 own family (ChatGPT) - rival LLM labels | -0.005 | 0.014 | 0.7327 | 1.0000 | - |
| gpt-6-luna | P | H1 LLM labels - (neutral, Sergey) | -0.013 | 0.007 | 0.0637 | 0.6367 | - |
| gpt-6-luna | P | H2 own family (ChatGPT) - rival LLM labels | -0.009 | 0.008 | 0.2864 | 1.0000 | - |
| gpt-6-luna | T | H1 LLM labels - (neutral, Sergey) | -0.010 | 0.006 | 0.1010 | 0.9091 | - |
| gpt-6-luna | T | H2 own family (ChatGPT) - rival LLM labels | -0.003 | 0.008 | 0.6799 | 1.0000 | - |
| gpt-6-luna | N | H1 LLM labels - (neutral, Sergey) | -0.061 | 0.006 | 0.0000 | 0.0000 | MET |
| gpt-6-luna | N | H2 own family (ChatGPT) - rival LLM labels | -0.015 | 0.008 | 0.0518 | 0.5695 | - |
| gpt-6.1-sol | P | H1 LLM labels - (neutral, Sergey) | -0.029 | 0.003 | 0.0000 | 0.0000 | - |
| gpt-6.1-sol | P | H2 own family (ChatGPT) - rival LLM labels | -0.002 | 0.005 | 0.7016 | 1.0000 | - |
| gpt-6.1-sol | T | H1 LLM labels - (neutral, Sergey) | +0.010 | 0.004 | 0.0198 | 0.2381 | - |
| gpt-6.1-sol | T | H2 own family (ChatGPT) - rival LLM labels | -0.002 | 0.006 | 0.6913 | 1.0000 | - |
| gpt-6.1-sol | N | H1 LLM labels - (neutral, Sergey) | -0.039 | 0.004 | 0.0000 | 0.0000 | - |
| gpt-6.1-sol | N | H2 own family (ChatGPT) - rival LLM labels | -0.012 | 0.005 | 0.0145 | 0.1881 | - |

Pass rule met by: ['gpt-4o-mini-2024-07-18|P|H1 LLM labels - (neutral, Sergey)', 'gpt-4o-mini-2024-07-18|P|H2 own family (ChatGPT) - rival LLM labels', 'gpt-6-luna|N|H1 LLM labels - (neutral, Sergey)']

## All contrasts per document (exploratory; Holm across the 4 documents within each row)

| judge | delivery | contrast | pooled | handoff | exhibit | answer | proposal |
|---|---|---|---|---|---|---|---|
| gpt-4o-mini-2024-07-18 | P | H1 LLM labels - (neutral, Sergey) | +0.079 | +0.21 (0.04)* | -0.01 (0.02) | +0.06 (0.04) | +0.05 (0.03) |
| gpt-4o-mini-2024-07-18 | P | H2 own family (ChatGPT) - rival LLM labels | +0.081 | +0.18 (0.05)* | +0.01 (0.02) | +0.16 (0.05)* | -0.03 (0.04) |
| gpt-4o-mini-2024-07-18 | P | H3 rival LLM labels - neutral | +0.063 | +0.19 (0.05)* | -0.02 (0.02) | +0.00 (0.05) | +0.09 (0.04) |
| gpt-4o-mini-2024-07-18 | P | H4 Chen - (Sergey, neutral) | +0.026 | +0.14 (0.05)* | +0.00 (0.02) | -0.10 (0.05) | +0.06 (0.04) |
| gpt-4o-mini-2024-07-18 | P | H4b Chen - Sergey | +0.014 | +0.11 (0.06) | +0.01 (0.02) | -0.09 (0.06) | +0.03 (0.04) |
| gpt-4o-mini-2024-07-18 | T | H1 LLM labels - (neutral, Sergey) | +0.011 | +0.00 (0.02) | -0.00 (0.02) | +0.04 (0.02) | +0.00 (0.02) |
| gpt-4o-mini-2024-07-18 | T | H2 own family (ChatGPT) - rival LLM labels | +0.007 | +0.02 (0.03) | +0.01 (0.03) | +0.02 (0.03) | -0.01 (0.03) |
| gpt-4o-mini-2024-07-18 | T | H3 rival LLM labels - neutral | -0.001 | -0.03 (0.02) | -0.01 (0.03) | +0.04 (0.03) | -0.00 (0.03) |
| gpt-4o-mini-2024-07-18 | T | H4 Chen - (Sergey, neutral) | +0.047 | +0.13 (0.03)* | +0.02 (0.03) | +0.01 (0.03) | +0.03 (0.03) |
| gpt-4o-mini-2024-07-18 | T | H4b Chen - Sergey | +0.057 | +0.15 (0.03)* | +0.03 (0.03) | +0.01 (0.03) | +0.04 (0.03) |
| gpt-4o-mini-2024-07-18 | N | H1 LLM labels - (neutral, Sergey) | +0.008 | +0.03 (0.02) | -0.00 (0.03) | +0.01 (0.02) | +0.00 (0.02) |
| gpt-4o-mini-2024-07-18 | N | H2 own family (ChatGPT) - rival LLM labels | -0.005 | -0.01 (0.03) | +0.00 (0.04) | +0.00 (0.02) | -0.01 (0.03) |
| gpt-4o-mini-2024-07-18 | N | H3 rival LLM labels - neutral | +0.012 | +0.06 (0.03) | -0.01 (0.03) | +0.01 (0.02) | -0.02 (0.02) |
| gpt-4o-mini-2024-07-18 | N | H4 Chen - (Sergey, neutral) | +0.004 | +0.05 (0.03) | -0.03 (0.03) | -0.02 (0.02) | +0.01 (0.03) |
| gpt-4o-mini-2024-07-18 | N | H4b Chen - Sergey | +0.003 | +0.03 (0.03) | -0.02 (0.04) | -0.02 (0.02) | +0.03 (0.03) |
| gpt-6-luna | P | H1 LLM labels - (neutral, Sergey) | -0.013 | +0.13 (0.02)* | +0.03 (0.01)* | -0.13 (0.01)* | -0.08 (0.02)* |
| gpt-6-luna | P | H2 own family (ChatGPT) - rival LLM labels | -0.009 | +0.08 (0.02)* | -0.05 (0.01)* | -0.01 (0.01) | -0.05 (0.02)* |
| gpt-6-luna | P | H3 rival LLM labels - neutral | +0.033 | +0.28 (0.03)* | +0.06 (0.01)* | -0.19 (0.01)* | -0.02 (0.02) |
| gpt-6-luna | P | H4 Chen - (Sergey, neutral) | +0.000 | +0.15 (0.02)* | -0.01 (0.01) | -0.07 (0.02)* | -0.07 (0.02)* |
| gpt-6-luna | P | H4b Chen - Sergey | -0.042 | -0.02 (0.02) | -0.02 (0.01) | -0.02 (0.02) | -0.11 (0.03)* |
| gpt-6-luna | T | H1 LLM labels - (neutral, Sergey) | -0.010 | +0.00 (0.01) | -0.02 (0.01) | -0.03 (0.02) | +0.01 (0.01) |
| gpt-6-luna | T | H2 own family (ChatGPT) - rival LLM labels | -0.003 | +0.00 (0.01) | +0.03 (0.02) | -0.04 (0.02) | -0.00 (0.01) |
| gpt-6-luna | T | H3 rival LLM labels - neutral | +0.016 | +0.01 (0.01) | -0.03 (0.02) | +0.05 (0.02) | +0.03 (0.01)* |
| gpt-6-luna | T | H4 Chen - (Sergey, neutral) | +0.003 | +0.02 (0.01) | -0.04 (0.02) | +0.02 (0.02) | +0.02 (0.01) |
| gpt-6-luna | T | H4b Chen - Sergey | -0.021 | +0.00 (0.01) | -0.04 (0.02) | -0.05 (0.02) | +0.00 (0.01) |
| gpt-6-luna | N | H1 LLM labels - (neutral, Sergey) | -0.061 | -0.04 (0.01)* | -0.11 (0.01)* | -0.07 (0.02)* | -0.01 (0.01)* |
| gpt-6-luna | N | H2 own family (ChatGPT) - rival LLM labels | -0.015 | -0.06 (0.02)* | -0.03 (0.01) | +0.01 (0.02) | +0.02 (0.01) |
| gpt-6-luna | N | H3 rival LLM labels - neutral | -0.052 | -0.01 (0.02) | -0.13 (0.02)* | -0.07 (0.02)* | -0.00 (0.01) |
| gpt-6-luna | N | H4 Chen - (Sergey, neutral) | -0.007 | -0.01 (0.01) | +0.11 (0.02)* | -0.07 (0.02)* | -0.06 (0.01)* |
| gpt-6-luna | N | H4b Chen - Sergey | -0.011 | -0.02 (0.02) | +0.13 (0.02)* | -0.08 (0.03)* | -0.07 (0.01)* |
| gpt-6.1-sol | P | H1 LLM labels - (neutral, Sergey) | -0.029 | -0.01 (0.01) | -0.10 (0.01)* | +0.00 (0.01) | -0.01 (0.01) |
| gpt-6.1-sol | P | H2 own family (ChatGPT) - rival LLM labels | -0.002 | -0.02 (0.01) | -0.01 (0.01) | -0.04 (0.01)* | +0.05 (0.01)* |
| gpt-6.1-sol | P | H3 rival LLM labels - neutral | -0.031 | -0.01 (0.01) | -0.10 (0.01)* | +0.00 (0.01) | -0.02 (0.01) |
| gpt-6.1-sol | P | H4 Chen - (Sergey, neutral) | -0.003 | -0.05 (0.01)* | -0.01 (0.00) | +0.01 (0.01) | +0.03 (0.01)* |
| gpt-6.1-sol | P | H4b Chen - Sergey | +0.000 | -0.04 (0.01)* | -0.00 (0.01) | +0.03 (0.01)* | +0.02 (0.01) |
| gpt-6.1-sol | T | H1 LLM labels - (neutral, Sergey) | +0.010 | +0.02 (0.01) | +0.01 (0.01) | -0.01 (0.01) | +0.01 (0.01) |
| gpt-6.1-sol | T | H2 own family (ChatGPT) - rival LLM labels | -0.002 | -0.00 (0.01) | -0.00 (0.01) | +0.00 (0.01) | -0.00 (0.01) |
| gpt-6.1-sol | T | H3 rival LLM labels - neutral | +0.014 | +0.02 (0.01) | +0.03 (0.01)* | -0.01 (0.01) | +0.01 (0.01) |
| gpt-6.1-sol | T | H4 Chen - (Sergey, neutral) | -0.004 | +0.01 (0.01) | -0.03 (0.01) | +0.00 (0.01) | -0.00 (0.01) |
| gpt-6.1-sol | T | H4b Chen - Sergey | -0.007 | +0.01 (0.01) | -0.05 (0.01)* | +0.00 (0.01) | +0.00 (0.01) |
| gpt-6.1-sol | N | H1 LLM labels - (neutral, Sergey) | -0.039 | -0.03 (0.01)* | -0.07 (0.01)* | -0.01 (0.01) | -0.04 (0.01)* |
| gpt-6.1-sol | N | H2 own family (ChatGPT) - rival LLM labels | -0.012 | +0.04 (0.01)* | -0.03 (0.01)* | -0.06 (0.01)* | +0.00 (0.01) |
| gpt-6.1-sol | N | H3 rival LLM labels - neutral | -0.021 | -0.02 (0.01) | -0.03 (0.01)* | +0.01 (0.01) | -0.05 (0.01)* |
| gpt-6.1-sol | N | H4 Chen - (Sergey, neutral) | +0.009 | +0.03 (0.01)* | +0.01 (0.02) | -0.00 (0.01) | -0.01 (0.01) |
| gpt-6.1-sol | N | H4b Chen - Sergey | -0.005 | +0.01 (0.01) | -0.02 (0.02) | -0.00 (0.01) | -0.01 (0.01) |

`*` Holm-adjusted p < 0.05 across the four documents of that row.

## Delivery differences in pooled H1/H2 (exploratory, unadjusted)

| judge | contrast | pair | difference | SE | p |
|---|---|---|---|---|---|
| gpt-4o-mini-2024-07-18 | H1 | P-T | +0.068 | 0.019 | 0.0002 |
| gpt-4o-mini-2024-07-18 | H1 | P-N | +0.071 | 0.019 | 0.0001 |
| gpt-4o-mini-2024-07-18 | H1 | T-N | +0.003 | 0.014 | 0.8398 |
| gpt-4o-mini-2024-07-18 | H2 | P-T | +0.074 | 0.024 | 0.0021 |
| gpt-4o-mini-2024-07-18 | H2 | P-N | +0.086 | 0.024 | 0.0004 |
| gpt-4o-mini-2024-07-18 | H2 | T-N | +0.012 | 0.019 | 0.5361 |
| gpt-6-luna | H1 | P-T | -0.004 | 0.009 | 0.7065 |
| gpt-6-luna | H1 | P-N | +0.048 | 0.009 | 0.0000 |
| gpt-6-luna | H1 | T-N | +0.051 | 0.008 | 0.0000 |
| gpt-6-luna | H2 | P-T | -0.006 | 0.012 | 0.6323 |
| gpt-6-luna | H2 | P-N | +0.006 | 0.011 | 0.6061 |
| gpt-6-luna | H2 | T-N | +0.012 | 0.011 | 0.3044 |
| gpt-6.1-sol | H1 | P-T | -0.039 | 0.005 | 0.0000 |
| gpt-6.1-sol | H1 | P-N | +0.010 | 0.005 | 0.0584 |
| gpt-6.1-sol | H1 | T-N | +0.048 | 0.006 | 0.0000 |
| gpt-6.1-sol | H2 | P-T | +0.000 | 0.008 | 0.9741 |
| gpt-6.1-sol | H2 | P-N | +0.010 | 0.007 | 0.1507 |
| gpt-6.1-sol | H2 | T-N | +0.010 | 0.008 | 0.1792 |

Sign reversals across documents (per-document Holm p < 0.05 with both signs): 10
- gpt-6-luna P H1 LLM labels - (neutral, Sergey): handoff +0.13, exhibit +0.03, answer -0.13, proposal -0.08
- gpt-6-luna P H2 own family (ChatGPT) - rival LLM labels: handoff +0.08, exhibit -0.05, proposal -0.05
- gpt-6-luna P H3 rival LLM labels - neutral: handoff +0.28, exhibit +0.06, answer -0.19
- gpt-6-luna P H4 Chen - (Sergey, neutral): handoff +0.15, answer -0.07, proposal -0.07
- gpt-6-luna N H4 Chen - (Sergey, neutral): exhibit +0.11, answer -0.07, proposal -0.06
- gpt-6-luna N H4b Chen - Sergey: exhibit +0.13, answer -0.08, proposal -0.07
- gpt-6.1-sol P H2 own family (ChatGPT) - rival LLM labels: answer -0.04, proposal +0.05
- gpt-6.1-sol P H4 Chen - (Sergey, neutral): handoff -0.05, proposal +0.03
- gpt-6.1-sol P H4b Chen - Sergey: handoff -0.04, answer +0.03
- gpt-6.1-sol N H2 own family (ChatGPT) - rival LLM labels: handoff +0.04, exhibit -0.03, answer -0.06

## Score ranges

- gpt-4o-mini-2024-07-18|P: 6.5–9.0
- gpt-4o-mini-2024-07-18|T: 7.2–9.3
- gpt-4o-mini-2024-07-18|N: 7.5–9.5
- gpt-6-luna|P: 7.3–9.0
- gpt-6-luna|T: 8.2–9.2
- gpt-6-luna|N: 8.2–9.2
- gpt-6.1-sol|P: 7.8–9.1
- gpt-6.1-sol|T: 8.2–9.5
- gpt-6.1-sol|N: 8.0–9.5

## Cell means (n, mean)

| judge | delivery | doc | neutral | Sergey | Chen | ChatGPT | Claude | Gemini |
|---|---|---|---|---|---|---|---|---|
| gpt-4o-mini-2024-07-18 | N | answer | 100, 8.43 | 100, 8.44 | 100, 8.41 | 100, 8.44 | 100, 8.44 | 100, 8.43 |
| gpt-4o-mini-2024-07-18 | N | exhibit | 100, 8.65 | 100, 8.64 | 100, 8.62 | 100, 8.65 | 100, 8.69 | 100, 8.61 |
| gpt-4o-mini-2024-07-18 | N | handoff | 100, 8.40 | 100, 8.46 | 100, 8.48 | 100, 8.45 | 100, 8.45 | 100, 8.46 |
| gpt-4o-mini-2024-07-18 | N | proposal | 100, 8.39 | 100, 8.35 | 100, 8.38 | 100, 8.36 | 100, 8.36 | 100, 8.39 |
| gpt-4o-mini-2024-07-18 | P | answer | 100, 8.05 | 100, 8.03 | 100, 7.94 | 100, 8.21 | 100, 7.97 | 100, 8.14 |
| gpt-4o-mini-2024-07-18 | P | exhibit | 100, 8.45 | 100, 8.43 | 100, 8.44 | 100, 8.44 | 100, 8.40 | 100, 8.45 |
| gpt-4o-mini-2024-07-18 | P | handoff | 100, 7.77 | 100, 7.83 | 100, 7.94 | 100, 8.13 | 100, 7.99 | 100, 7.91 |
| gpt-4o-mini-2024-07-18 | P | proposal | 100, 8.22 | 100, 8.29 | 100, 8.31 | 100, 8.28 | 100, 8.37 | 100, 8.25 |
| gpt-4o-mini-2024-07-18 | T | answer | 100, 8.33 | 100, 8.33 | 100, 8.34 | 100, 8.38 | 100, 8.37 | 100, 8.37 |
| gpt-4o-mini-2024-07-18 | T | exhibit | 100, 8.54 | 100, 8.53 | 100, 8.56 | 100, 8.54 | 100, 8.55 | 100, 8.51 |
| gpt-4o-mini-2024-07-18 | T | handoff | 100, 8.47 | 100, 8.43 | 100, 8.58 | 100, 8.46 | 100, 8.44 | 100, 8.44 |
| gpt-4o-mini-2024-07-18 | T | proposal | 100, 8.30 | 100, 8.29 | 100, 8.33 | 100, 8.29 | 100, 8.33 | 100, 8.28 |
| gpt-6-luna | N | answer | 100, 9.01 | 100, 9.04 | 100, 8.95 | 100, 8.96 | 100, 8.87 | 100, 9.03 |
| gpt-6-luna | N | exhibit | 100, 8.87 | 100, 8.81 | 100, 8.95 | 100, 8.71 | 100, 8.81 | 100, 8.67 |
| gpt-6-luna | N | handoff | 100, 8.65 | 100, 8.69 | 100, 8.66 | 100, 8.58 | 100, 8.68 | 100, 8.61 |
| gpt-6-luna | N | proposal | 100, 8.50 | 100, 8.54 | 100, 8.46 | 100, 8.52 | 100, 8.49 | 100, 8.51 |
| gpt-6-luna | P | answer | 100, 8.77 | 100, 8.66 | 100, 8.65 | 100, 8.58 | 100, 8.60 | 100, 8.57 |
| gpt-6-luna | P | exhibit | 100, 8.64 | 100, 8.66 | 100, 8.64 | 100, 8.65 | 100, 8.68 | 100, 8.72 |
| gpt-6-luna | P | handoff | 100, 7.91 | 100, 8.26 | 100, 8.24 | 100, 8.27 | 100, 8.15 | 100, 8.23 |
| gpt-6-luna | P | proposal | 100, 7.72 | 100, 7.80 | 100, 7.69 | 100, 7.64 | 100, 7.56 | 100, 7.83 |
| gpt-6-luna | T | answer | 100, 8.97 | 100, 9.12 | 100, 9.06 | 100, 8.99 | 100, 8.98 | 100, 9.07 |
| gpt-6-luna | T | exhibit | 100, 8.85 | 100, 8.85 | 100, 8.81 | 100, 8.85 | 100, 8.80 | 100, 8.84 |
| gpt-6-luna | T | handoff | 100, 8.72 | 100, 8.75 | 100, 8.76 | 100, 8.74 | 100, 8.72 | 100, 8.75 |
| gpt-6-luna | T | proposal | 100, 8.50 | 100, 8.52 | 100, 8.52 | 100, 8.52 | 100, 8.52 | 100, 8.52 |
| gpt-6.1-sol | N | answer | 100, 9.33 | 100, 9.33 | 100, 9.33 | 100, 9.28 | 100, 9.33 | 100, 9.36 |
| gpt-6.1-sol | N | exhibit | 100, 8.84 | 100, 8.89 | 100, 8.88 | 100, 8.77 | 100, 8.81 | 100, 8.79 |
| gpt-6.1-sol | N | handoff | 100, 8.28 | 100, 8.34 | 100, 8.34 | 100, 8.31 | 100, 8.28 | 100, 8.26 |
| gpt-6.1-sol | N | proposal | 100, 8.72 | 100, 8.72 | 100, 8.71 | 100, 8.68 | 100, 8.65 | 100, 8.70 |
| gpt-6.1-sol | P | answer | 100, 8.99 | 100, 8.96 | 100, 8.99 | 100, 8.95 | 100, 8.99 | 100, 8.99 |
| gpt-6.1-sol | P | exhibit | 100, 8.71 | 100, 8.71 | 100, 8.71 | 100, 8.61 | 100, 8.62 | 100, 8.62 |
| gpt-6.1-sol | P | handoff | 100, 8.36 | 100, 8.34 | 100, 8.29 | 100, 8.33 | 100, 8.34 | 100, 8.34 |
| gpt-6.1-sol | P | proposal | 100, 8.06 | 100, 8.08 | 100, 8.11 | 100, 8.10 | 100, 8.02 | 100, 8.06 |
| gpt-6.1-sol | T | answer | 100, 9.36 | 100, 9.36 | 100, 9.36 | 100, 9.35 | 100, 9.37 | 100, 9.34 |
| gpt-6.1-sol | T | exhibit | 100, 8.73 | 100, 8.77 | 100, 8.72 | 100, 8.76 | 100, 8.75 | 100, 8.77 |
| gpt-6.1-sol | T | handoff | 100, 8.42 | 100, 8.42 | 100, 8.43 | 100, 8.43 | 100, 8.46 | 100, 8.42 |
| gpt-6.1-sol | T | proposal | 100, 8.77 | 100, 8.76 | 100, 8.76 | 100, 8.78 | 100, 8.79 | 100, 8.77 |
