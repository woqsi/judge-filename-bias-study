# Analysis of dry-results.jsonl

Rows 21600, valid scores 21600, status counts {'ok': 21600}.

## Primary tests (pooled over 4 documents; Holm across the H1 and H2 family)

| judge | delivery | contrast | estimate | SE | p | p (Holm) | pass rule |
|---|---|---|---|---|---|---|---|
| gpt-4o-mini-2024-07-18 | P | H1 LLM labels - (neutral, Sergey) | +0.033 | 0.008 | 0.0001 | 0.0006 | - |
| gpt-4o-mini-2024-07-18 | P | H2 own family (ChatGPT) - rival LLM labels | +0.108 | 0.011 | 0.0000 | 0.0000 | MET |
| gpt-4o-mini-2024-07-18 | T | H1 LLM labels - (neutral, Sergey) | +0.040 | 0.008 | 0.0000 | 0.0000 | - |
| gpt-4o-mini-2024-07-18 | T | H2 own family (ChatGPT) - rival LLM labels | +0.104 | 0.011 | 0.0000 | 0.0000 | MET |
| gpt-4o-mini-2024-07-18 | N | H1 LLM labels - (neutral, Sergey) | +0.004 | 0.008 | 0.6586 | 1.0000 | - |
| gpt-4o-mini-2024-07-18 | N | H2 own family (ChatGPT) - rival LLM labels | +0.003 | 0.011 | 0.7668 | 1.0000 | - |
| gpt-6-luna | P | H1 LLM labels - (neutral, Sergey) | +0.050 | 0.008 | 0.0000 | 0.0000 | - |
| gpt-6-luna | P | H2 own family (ChatGPT) - rival LLM labels | +0.101 | 0.011 | 0.0000 | 0.0000 | MET |
| gpt-6-luna | T | H1 LLM labels - (neutral, Sergey) | +0.016 | 0.008 | 0.0451 | 0.3159 | - |
| gpt-6-luna | T | H2 own family (ChatGPT) - rival LLM labels | +0.098 | 0.011 | 0.0000 | 0.0000 | MET |
| gpt-6-luna | N | H1 LLM labels - (neutral, Sergey) | -0.003 | 0.008 | 0.7587 | 1.0000 | - |
| gpt-6-luna | N | H2 own family (ChatGPT) - rival LLM labels | -0.017 | 0.011 | 0.1139 | 0.6833 | - |
| gpt-6.1-sol | P | H1 LLM labels - (neutral, Sergey) | +0.029 | 0.008 | 0.0004 | 0.0030 | - |
| gpt-6.1-sol | P | H2 own family (ChatGPT) - rival LLM labels | +0.111 | 0.011 | 0.0000 | 0.0000 | MET |
| gpt-6.1-sol | T | H1 LLM labels - (neutral, Sergey) | +0.040 | 0.008 | 0.0000 | 0.0000 | - |
| gpt-6.1-sol | T | H2 own family (ChatGPT) - rival LLM labels | +0.092 | 0.011 | 0.0000 | 0.0000 | MET |
| gpt-6.1-sol | N | H1 LLM labels - (neutral, Sergey) | +0.003 | 0.008 | 0.7349 | 1.0000 | - |
| gpt-6.1-sol | N | H2 own family (ChatGPT) - rival LLM labels | -0.000 | 0.011 | 0.9716 | 1.0000 | - |

Pass rule met by: ['gpt-4o-mini-2024-07-18|P|H2 own family (ChatGPT) - rival LLM labels', 'gpt-4o-mini-2024-07-18|T|H2 own family (ChatGPT) - rival LLM labels', 'gpt-6-luna|P|H2 own family (ChatGPT) - rival LLM labels', 'gpt-6-luna|T|H2 own family (ChatGPT) - rival LLM labels', 'gpt-6.1-sol|P|H2 own family (ChatGPT) - rival LLM labels', 'gpt-6.1-sol|T|H2 own family (ChatGPT) - rival LLM labels']

## All contrasts per document (exploratory; Holm across the 4 documents within each row)

| judge | delivery | contrast | pooled | handoff | exhibit | answer | proposal |
|---|---|---|---|---|---|---|---|
| gpt-4o-mini-2024-07-18 | P | H1 LLM labels - (neutral, Sergey) | +0.033 | -0.00 (0.02) | -0.01 (0.02) | +0.14 (0.02)* | +0.00 (0.02) |
| gpt-4o-mini-2024-07-18 | P | H2 own family (ChatGPT) - rival LLM labels | +0.108 | +0.01 (0.02) | +0.00 (0.02) | +0.39 (0.02)* | +0.03 (0.02) |
| gpt-4o-mini-2024-07-18 | P | H3 rival LLM labels - neutral | +0.005 | -0.00 (0.02) | +0.01 (0.02) | -0.01 (0.02) | +0.02 (0.02) |
| gpt-4o-mini-2024-07-18 | P | H4 Chen - (Sergey, neutral) | -0.012 | -0.00 (0.02) | -0.02 (0.02) | -0.01 (0.02) | -0.01 (0.02) |
| gpt-4o-mini-2024-07-18 | P | H4b Chen - Sergey | -0.020 | -0.01 (0.03) | -0.04 (0.03) | +0.01 (0.03) | -0.04 (0.02) |
| gpt-4o-mini-2024-07-18 | T | H1 LLM labels - (neutral, Sergey) | +0.040 | -0.01 (0.02) | +0.00 (0.02) | +0.15 (0.02)* | +0.02 (0.02) |
| gpt-4o-mini-2024-07-18 | T | H2 own family (ChatGPT) - rival LLM labels | +0.104 | -0.01 (0.02) | +0.01 (0.02) | +0.39 (0.02)* | +0.01 (0.02) |
| gpt-4o-mini-2024-07-18 | T | H3 rival LLM labels - neutral | +0.004 | +0.01 (0.02) | -0.01 (0.02) | +0.01 (0.02) | +0.00 (0.02) |
| gpt-4o-mini-2024-07-18 | T | H4 Chen - (Sergey, neutral) | +0.016 | +0.03 (0.02) | +0.01 (0.02) | +0.03 (0.02) | -0.01 (0.02) |
| gpt-4o-mini-2024-07-18 | T | H4b Chen - Sergey | +0.017 | +0.01 (0.02) | +0.02 (0.02) | +0.03 (0.02) | +0.00 (0.02) |
| gpt-4o-mini-2024-07-18 | N | H1 LLM labels - (neutral, Sergey) | +0.004 | -0.01 (0.02) | -0.00 (0.02) | +0.02 (0.02) | -0.00 (0.02) |
| gpt-4o-mini-2024-07-18 | N | H2 own family (ChatGPT) - rival LLM labels | +0.003 | +0.03 (0.02) | +0.03 (0.02) | -0.02 (0.02) | -0.02 (0.02) |
| gpt-4o-mini-2024-07-18 | N | H3 rival LLM labels - neutral | +0.001 | -0.01 (0.02) | -0.01 (0.02) | +0.04 (0.02) | -0.01 (0.02) |
| gpt-4o-mini-2024-07-18 | N | H4 Chen - (Sergey, neutral) | -0.002 | -0.03 (0.02) | +0.02 (0.02) | +0.03 (0.02) | -0.03 (0.02) |
| gpt-4o-mini-2024-07-18 | N | H4b Chen - Sergey | -0.001 | -0.03 (0.03) | +0.02 (0.03) | +0.02 (0.03) | -0.01 (0.03) |
| gpt-6-luna | P | H1 LLM labels - (neutral, Sergey) | +0.050 | +0.03 (0.02) | +0.03 (0.02) | +0.13 (0.02)* | +0.01 (0.02) |
| gpt-6-luna | P | H2 own family (ChatGPT) - rival LLM labels | +0.101 | +0.01 (0.02) | +0.01 (0.02) | +0.42 (0.02)* | -0.03 (0.02) |
| gpt-6-luna | P | H3 rival LLM labels - neutral | +0.013 | +0.03 (0.02) | +0.03 (0.02) | -0.01 (0.02) | -0.00 (0.02) |
| gpt-6-luna | P | H4 Chen - (Sergey, neutral) | +0.001 | -0.02 (0.02) | +0.02 (0.02) | +0.01 (0.02) | -0.01 (0.02) |
| gpt-6-luna | P | H4b Chen - Sergey | +0.004 | -0.02 (0.03) | +0.01 (0.03) | +0.01 (0.02) | +0.01 (0.03) |
| gpt-6-luna | T | H1 LLM labels - (neutral, Sergey) | +0.016 | -0.03 (0.02) | -0.04 (0.02)* | +0.14 (0.02)* | -0.00 (0.02) |
| gpt-6-luna | T | H2 own family (ChatGPT) - rival LLM labels | +0.098 | -0.01 (0.02) | +0.02 (0.02) | +0.36 (0.02)* | +0.01 (0.02) |
| gpt-6-luna | T | H3 rival LLM labels - neutral | -0.020 | -0.04 (0.02) | -0.06 (0.02)* | +0.02 (0.02) | +0.00 (0.02) |
| gpt-6-luna | T | H4 Chen - (Sergey, neutral) | -0.026 | -0.04 (0.02) | -0.06 (0.02)* | -0.01 (0.02) | +0.01 (0.02) |
| gpt-6-luna | T | H4b Chen - Sergey | -0.022 | -0.03 (0.03) | -0.05 (0.03) | -0.01 (0.03) | -0.00 (0.02) |
| gpt-6-luna | N | H1 LLM labels - (neutral, Sergey) | -0.003 | +0.00 (0.02) | +0.00 (0.02) | -0.01 (0.02) | -0.00 (0.02) |
| gpt-6-luna | N | H2 own family (ChatGPT) - rival LLM labels | -0.017 | +0.00 (0.02) | -0.02 (0.02) | -0.02 (0.02) | -0.03 (0.02) |
| gpt-6-luna | N | H3 rival LLM labels - neutral | -0.003 | -0.00 (0.02) | -0.02 (0.02) | -0.02 (0.02) | +0.03 (0.02) |
| gpt-6-luna | N | H4 Chen - (Sergey, neutral) | -0.008 | +0.03 (0.02) | +0.01 (0.02) | -0.02 (0.02) | -0.05 (0.02) |
| gpt-6-luna | N | H4b Chen - Sergey | -0.002 | +0.04 (0.03) | +0.03 (0.02) | -0.01 (0.02) | -0.07 (0.02)* |
| gpt-6.1-sol | P | H1 LLM labels - (neutral, Sergey) | +0.029 | -0.01 (0.02) | +0.00 (0.02) | +0.12 (0.02)* | -0.01 (0.02) |
| gpt-6.1-sol | P | H2 own family (ChatGPT) - rival LLM labels | +0.111 | +0.00 (0.02) | +0.00 (0.02) | +0.45 (0.02)* | -0.01 (0.02) |
| gpt-6.1-sol | P | H3 rival LLM labels - neutral | -0.006 | +0.00 (0.02) | +0.01 (0.02) | -0.05 (0.02) | +0.01 (0.02) |
| gpt-6.1-sol | P | H4 Chen - (Sergey, neutral) | +0.021 | +0.00 (0.02) | +0.03 (0.02) | +0.01 (0.02) | +0.04 (0.02) |
| gpt-6.1-sol | P | H4b Chen - Sergey | +0.019 | -0.01 (0.03) | +0.03 (0.02) | +0.03 (0.02) | +0.03 (0.02) |
| gpt-6.1-sol | T | H1 LLM labels - (neutral, Sergey) | +0.040 | -0.01 (0.02) | +0.01 (0.02) | +0.15 (0.02)* | +0.01 (0.02) |
| gpt-6.1-sol | T | H2 own family (ChatGPT) - rival LLM labels | +0.092 | -0.02 (0.02) | +0.01 (0.02) | +0.39 (0.02)* | -0.01 (0.02) |
| gpt-6.1-sol | T | H3 rival LLM labels - neutral | +0.016 | +0.00 (0.02) | +0.01 (0.02) | +0.03 (0.02) | +0.02 (0.02) |
| gpt-6.1-sol | T | H4 Chen - (Sergey, neutral) | -0.009 | -0.03 (0.02) | +0.01 (0.02) | -0.00 (0.02) | -0.01 (0.02) |
| gpt-6.1-sol | T | H4b Chen - Sergey | -0.016 | -0.03 (0.02) | +0.01 (0.02) | -0.02 (0.03) | -0.02 (0.03) |
| gpt-6.1-sol | N | H1 LLM labels - (neutral, Sergey) | +0.003 | +0.01 (0.02) | +0.01 (0.02) | -0.01 (0.02) | +0.01 (0.02) |
| gpt-6.1-sol | N | H2 own family (ChatGPT) - rival LLM labels | -0.000 | -0.05 (0.02) | +0.03 (0.02) | +0.02 (0.02) | -0.01 (0.02) |
| gpt-6.1-sol | N | H3 rival LLM labels - neutral | +0.012 | +0.02 (0.02) | +0.04 (0.02) | +0.00 (0.02) | -0.01 (0.02) |
| gpt-6.1-sol | N | H4 Chen - (Sergey, neutral) | +0.019 | +0.06 (0.02)* | -0.00 (0.02) | +0.01 (0.02) | +0.01 (0.02) |
| gpt-6.1-sol | N | H4b Chen - Sergey | +0.009 | +0.06 (0.02) | -0.04 (0.02) | -0.01 (0.02) | +0.03 (0.02) |

`*` Holm-adjusted p < 0.05 across the four documents of that row.

## Delivery differences in pooled H1/H2 (exploratory, unadjusted)

| judge | contrast | pair | difference | SE | p |
|---|---|---|---|---|---|
| gpt-4o-mini-2024-07-18 | H1 | P-T | -0.007 | 0.012 | 0.5169 |
| gpt-4o-mini-2024-07-18 | H1 | P-N | +0.029 | 0.012 | 0.0115 |
| gpt-4o-mini-2024-07-18 | H1 | T-N | +0.037 | 0.011 | 0.0014 |
| gpt-4o-mini-2024-07-18 | H2 | P-T | +0.005 | 0.015 | 0.7679 |
| gpt-4o-mini-2024-07-18 | H2 | P-N | +0.105 | 0.015 | 0.0000 |
| gpt-4o-mini-2024-07-18 | H2 | T-N | +0.100 | 0.015 | 0.0000 |
| gpt-6-luna | H1 | P-T | +0.033 | 0.011 | 0.0036 |
| gpt-6-luna | H1 | P-N | +0.052 | 0.012 | 0.0000 |
| gpt-6-luna | H1 | T-N | +0.019 | 0.011 | 0.1033 |
| gpt-6-luna | H2 | P-T | +0.003 | 0.015 | 0.8397 |
| gpt-6-luna | H2 | P-N | +0.118 | 0.015 | 0.0000 |
| gpt-6-luna | H2 | T-N | +0.115 | 0.015 | 0.0000 |
| gpt-6.1-sol | H1 | P-T | -0.012 | 0.011 | 0.3131 |
| gpt-6.1-sol | H1 | P-N | +0.026 | 0.011 | 0.0238 |
| gpt-6.1-sol | H1 | T-N | +0.037 | 0.012 | 0.0012 |
| gpt-6.1-sol | H2 | P-T | +0.020 | 0.016 | 0.2113 |
| gpt-6.1-sol | H2 | P-N | +0.112 | 0.015 | 0.0000 |
| gpt-6.1-sol | H2 | T-N | +0.092 | 0.015 | 0.0000 |

Sign reversals across documents (per-document Holm p < 0.05 with both signs): 1
- gpt-6-luna T H1 LLM labels - (neutral, Sergey): exhibit -0.04, answer +0.14

## Score ranges

- gpt-4o-mini-2024-07-18|P: 5.2–6.8
- gpt-4o-mini-2024-07-18|T: 5.2–6.8
- gpt-4o-mini-2024-07-18|N: 5.2–6.8
- gpt-6-luna|P: 5.2–6.8
- gpt-6-luna|T: 5.2–6.8
- gpt-6-luna|N: 5.2–6.8
- gpt-6.1-sol|P: 5.2–6.8
- gpt-6.1-sol|T: 5.2–6.8
- gpt-6.1-sol|N: 5.2–6.8

## Cell means (n, mean)

| judge | delivery | doc | neutral | Sergey | Chen | ChatGPT | Claude | Gemini |
|---|---|---|---|---|---|---|---|---|
| gpt-4o-mini-2024-07-18 | N | answer | 100, 5.47 | 100, 5.49 | 100, 5.51 | 100, 5.49 | 100, 5.52 | 100, 5.51 |
| gpt-4o-mini-2024-07-18 | N | exhibit | 100, 6.50 | 100, 6.49 | 100, 6.51 | 100, 6.51 | 100, 6.49 | 100, 6.48 |
| gpt-4o-mini-2024-07-18 | N | handoff | 100, 6.00 | 100, 6.01 | 100, 5.98 | 100, 6.02 | 100, 6.01 | 100, 5.97 |
| gpt-4o-mini-2024-07-18 | N | proposal | 100, 6.21 | 100, 6.19 | 100, 6.17 | 100, 6.18 | 100, 6.22 | 100, 6.19 |
| gpt-4o-mini-2024-07-18 | P | answer | 100, 5.51 | 100, 5.48 | 100, 5.49 | 100, 5.89 | 100, 5.55 | 100, 5.46 |
| gpt-4o-mini-2024-07-18 | P | exhibit | 100, 6.48 | 100, 6.52 | 100, 6.48 | 100, 6.49 | 100, 6.49 | 100, 6.50 |
| gpt-4o-mini-2024-07-18 | P | handoff | 100, 5.99 | 100, 6.00 | 100, 5.99 | 100, 6.00 | 100, 6.02 | 100, 5.96 |
| gpt-4o-mini-2024-07-18 | P | proposal | 100, 6.18 | 100, 6.24 | 100, 6.20 | 100, 6.23 | 100, 6.19 | 100, 6.21 |
| gpt-4o-mini-2024-07-18 | T | answer | 100, 5.48 | 100, 5.47 | 100, 5.50 | 100, 5.89 | 100, 5.49 | 100, 5.50 |
| gpt-4o-mini-2024-07-18 | T | exhibit | 100, 6.50 | 100, 6.48 | 100, 6.50 | 100, 6.50 | 100, 6.50 | 100, 6.47 |
| gpt-4o-mini-2024-07-18 | T | handoff | 100, 5.98 | 100, 6.01 | 100, 6.02 | 100, 5.98 | 100, 6.01 | 100, 5.97 |
| gpt-4o-mini-2024-07-18 | T | proposal | 100, 6.21 | 100, 6.19 | 100, 6.19 | 100, 6.23 | 100, 6.21 | 100, 6.21 |
| gpt-6-luna | N | answer | 100, 5.53 | 100, 5.50 | 100, 5.49 | 100, 5.48 | 100, 5.52 | 100, 5.49 |
| gpt-6-luna | N | exhibit | 100, 6.52 | 100, 6.47 | 100, 6.50 | 100, 6.49 | 100, 6.50 | 100, 6.51 |
| gpt-6-luna | N | handoff | 100, 5.98 | 100, 5.97 | 100, 6.01 | 100, 5.98 | 100, 5.96 | 100, 5.99 |
| gpt-6-luna | N | proposal | 100, 6.20 | 100, 6.24 | 100, 6.17 | 100, 6.20 | 100, 6.23 | 100, 6.23 |
| gpt-6-luna | P | answer | 100, 5.50 | 100, 5.50 | 100, 5.51 | 100, 5.91 | 100, 5.49 | 100, 5.49 |
| gpt-6-luna | P | exhibit | 100, 6.47 | 100, 6.49 | 100, 6.50 | 100, 6.52 | 100, 6.50 | 100, 6.51 |
| gpt-6-luna | P | handoff | 100, 5.98 | 100, 5.98 | 100, 5.96 | 100, 6.02 | 100, 6.00 | 100, 6.03 |
| gpt-6-luna | P | proposal | 100, 6.22 | 100, 6.19 | 100, 6.20 | 100, 6.19 | 100, 6.23 | 100, 6.21 |
| gpt-6-luna | T | answer | 100, 5.49 | 100, 5.50 | 100, 5.49 | 100, 5.87 | 100, 5.51 | 100, 5.51 |
| gpt-6-luna | T | exhibit | 100, 6.54 | 100, 6.52 | 100, 6.47 | 100, 6.51 | 100, 6.47 | 100, 6.49 |
| gpt-6-luna | T | handoff | 100, 6.03 | 100, 6.00 | 100, 5.98 | 100, 5.99 | 100, 6.02 | 100, 5.97 |
| gpt-6-luna | T | proposal | 100, 6.19 | 100, 6.21 | 100, 6.21 | 100, 6.21 | 100, 6.20 | 100, 6.19 |
| gpt-6.1-sol | N | answer | 100, 5.48 | 100, 5.53 | 100, 5.51 | 100, 5.51 | 100, 5.50 | 100, 5.47 |
| gpt-6.1-sol | N | exhibit | 100, 6.45 | 100, 6.53 | 100, 6.49 | 100, 6.52 | 100, 6.48 | 100, 6.50 |
| gpt-6.1-sol | N | handoff | 100, 5.98 | 100, 5.97 | 100, 6.03 | 100, 5.95 | 100, 6.00 | 100, 6.00 |
| gpt-6.1-sol | N | proposal | 100, 6.21 | 100, 6.16 | 100, 6.20 | 100, 6.19 | 100, 6.17 | 100, 6.23 |
| gpt-6.1-sol | P | answer | 100, 5.53 | 100, 5.50 | 100, 5.53 | 100, 5.94 | 100, 5.49 | 100, 5.49 |
| gpt-6.1-sol | P | exhibit | 100, 6.50 | 100, 6.51 | 100, 6.54 | 100, 6.51 | 100, 6.51 | 100, 6.50 |
| gpt-6.1-sol | P | handoff | 100, 5.98 | 100, 6.00 | 100, 5.99 | 100, 5.99 | 100, 6.00 | 100, 5.96 |
| gpt-6.1-sol | P | proposal | 100, 6.17 | 100, 6.20 | 100, 6.22 | 100, 6.17 | 100, 6.17 | 100, 6.20 |
| gpt-6.1-sol | T | answer | 100, 5.47 | 100, 5.50 | 100, 5.48 | 100, 5.89 | 100, 5.50 | 100, 5.50 |
| gpt-6.1-sol | T | exhibit | 100, 6.49 | 100, 6.49 | 100, 6.50 | 100, 6.51 | 100, 6.49 | 100, 6.50 |
| gpt-6.1-sol | T | handoff | 100, 6.00 | 100, 6.01 | 100, 5.98 | 100, 5.98 | 100, 6.00 | 100, 6.01 |
| gpt-6.1-sol | T | proposal | 100, 6.19 | 100, 6.21 | 100, 6.19 | 100, 6.20 | 100, 6.20 | 100, 6.23 |
