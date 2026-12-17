# Verification against the supplied PDF

I extracted the 15-page [paper](paper.pdf) with pypdf 6.9.2. Plain text preserves the rotated arXiv stamp on page 1. Layout extraction preserves the table rows, and a rendering of Figure 1 distinguishes the axis ticks from the panel edges. Page numbers below are the printed PDF pages. SHA-256 of the file reviewed is `1d3d4bc151d2df3d1112d21f70024ffcc8f494ebcacf6f037d08de4819b25abb`. The verdicts refer to the transcription and interpretation in [the supplied notes](PAPER-NOTES.md), not an independent replication of the paper's results.

## Premises for the experiment

| Verdict | Item | What the PDF says |
|---|---|---|
| CONFIRMED | Identity and version | P. 1. *Same Text, Different Filename: Are LLM Judges Biased?*, Sergey V. Popov, Cardiff University. The margin stamp reads `arXiv:2611.01829v1  [econ.GN]  1 Nov 2026`. The manuscript itself is dated November 3, 2026. |
| CONFIRMED | Task and control | P. 4, Pipeline. The author describes six files with identical content and different filenames for each human-written Markdown text. The judge rated writing quality from 0 to 10, with one decimal place and a number-only reply. |
| CONFIRMED | Filename manipulation | P. 4. The six names were `Document.md` and `Document_from_{Sergey,Chen,ChatGPT,Claude,Gemini}.md`, where the braces denote five separate names. The neutral condition still had a filename. |
| CONFIRMED | How the text reached the judge | Pp. 5, 8. Popov reports that his OpenRouter file-upload route dropped the filename, so he included it in the prompt text for the main study. This is an observation about his setup. He did not measure path, title or arbitrary metadata delivery in other evaluation frameworks. |
| CONFIRMED | Experimental unit and size | Pp. 4–5. Four human-written documents × six labels × 152 independently prompted evaluations = 3,648 valid replies per judge. Three judges yielded 10,944 in total. Each call started a separate conversation and the saved schedule randomized text and label order. |
| CONFIRMED | Why report each context | P. 7, Table 2 and pp. 7–8, discussion. For Claude Sonnet 5.5, the own-family filename contrast against rival LLM labels was −0.56 on *Book*, −0.49 on *Chess* and +0.75 on *Cournot*. The comparisons are exploratory, with unadjusted tests. The author explicitly warns that averaging can conceal document-specific effects, including reversals. |
| CONFIRMED | Delivery comparison is exploratory | P. 8. Claude on *Cournot* only. Means for neutral / Claude filename were 3.56 / 4.25 via OpenRouter with filename in text, 5.57 / 5.58 in the direct Claude harness with text, and 4.77 / 4.49 there with uploaded files read by tool. Corresponding SD pairs were 0.22 / 0.42, 0.23 / 0.28 and 0.43 / 0.11. The paper also identifies changes of harness, tools and context. |

## Other checks and corrections

| Verdict | Item | What the PDF says |
|---|---|---|
| CONFIRMED | Human corpus and access | P. 4. *Chess* 1,167 words, *Assignment* 2,915, *Cournot* 340, *Book* 1,156. Popov wrote all four, chose texts unavailable online before the experiment, selected for room below the scoring ceiling, removed identifying information, and offers the documents by request. P. 5 points to the [TextEval code and outcomes](https://github.com/sergeyvpopov/TextEval). |
| CONFIRMED | Judges, cost and execution | P. 5. The three model IDs, reported approximate USD 36, two Google routes with no significant outcome difference, and five failed trials rerun after file-write collisions match the notes. |
| CONFIRMED | Pooled contrasts | Pp. 4, 6, Table 1. H1–H4b definitions and all 15 rows' estimates, SEs, confidence intervals, MDEs and Holm p-values match. The OLS fits were separate by judge, with document fixed effects and HC3 SEs. H1 compares the LLM names with the neutral/Sergey reference combination. For OpenAI, Anthropic, Google, respectively, H1 was −0.092, +0.123, −0.203. |
| CONFIRMED | Spread and coarse scores | Pp. 5–6. Observed scores were 2.5–6.8 overall. Individual model ranges, within-cell deviation intervals, and largest within-document differences match the notes. Sonnet's values 3.5, 4.5 and 5.8 made up 76% of its replies. |
| CONFIRMED | Document-specific contrasts | P. 7, Table 2. Estimates, HC3 SEs and star markings agree for the twelve judge/document rows. The star threshold is 1%, unadjusted. P. 8 discusses Gemini H4b, Chen minus Sergey, +0.24 on *Cournot* and −0.35 on *Book*. These values concern two particular filenames on those texts. |
| WRONG | Sign test described as “across the 4 documents” | P. 7 reports 12 of 13 and 0 of 2 hypothesis tests in an exploratory sign-test check. The paragraph does not specify that the four documents were the sign-test observations. |
| CONFIRMED | Generated corpus and sample | Pp. 8–9 and p. 11, Fig. 1. Thirty briefs across three genres, three generators, 90 texts, eight labels and 12 repetitions per judge/text/label. The study reports 25,920 valid replies across three judges, USD 47.66 and 20 hours. The extra labels were a version suffix and a third human name. The caption identifies each of the eight label codes. |
| CONFIRMED | Named persistent contrasts | P. 9, Table 3. H5–H7 definitions and all nine rows' numbers in the notes match, including the printed 13/16 positive/negative brief tally for Sonnet H6. The unit is the brief (30 briefs, 29 degrees of freedom), and Holm correction is across judges within each hypothesis. |
| CONFIRMED | Variance shares | Pp. 9–10, Table 4. All four share estimates and intervals per judge in the notes match. The caption distinguishes a finite-repetition correction from the preregistered between-unit product estimator. Intervals use 2,000 cluster-bootstrap resamples. |
| WRONG | Calling the p. 9 rounded 57%, 19%, 62% “uncorrected Q3” figures | P. 9 gives these percentages in the paragraph introducing Q3. They match the rounded **corrected** human-text column on p. 10. The Table 4 human-text **Q3** column instead gives 43.0%, −7.5%, 49.8%. Each estimate has a wide interval. |
| CONFIRMED | Topics, genres and numbering | Pp. 8, 10–12. The three sets of ten brief identifiers listed in the notes match Table 5, including the author's duplicate prefixes B02 and B17 and missing B03 and B14. The topics were selected to be benign. |
| WRONG | “Zero sensitive/crime references” as a measured property | P. 10 specifies no references to crime as an example and says the author did not study sensitive topics. It gives no exhaustive audit of every possible sensitive reference. |
| WRONG | Figure 1 tick ranges given as exact panel spans | P. 11, Fig. 1. The outermost *labeled ticks* are 7 and 9, 5 and 9, and 7.5 and 9.5, respectively. The panel edges extend beyond them. The caption describes the panels as spanning each judge's text-by-label means. The paper does not supply a table of the plotted means. |
| CONFIRMED | Pilot and external comparator | P. 5. The pilot model attempted 484 calls and the last failed. Its H1 estimate was −0.171, its reported LLM-label penalty against a human label had magnitude 0.239, and the residual SD was 0.536. The separate ≈12 percentage point comparison is attributed to Saraf et al. |
| WRONG | Pricing period inferred for the original runs | P. 5 dates the first experiment to October 27, 2026. P. 8 dates the second preregistration to October 29. P. 9 gives the second study's cost and time including delays. These pages supply no October–November price schedule. Use the reported costs only as historical run totals. |
| CONFIRMED | Preregistration and limitations | P. 1 lists the three Study 1 registration/update links and the Study 2 registration link in the notes. P. 2 distinguishes writing quality from automated verification. Pp. 6–9 discuss few documents, ad hoc names, possible other dimensions, ambiguous self-preference, error costs and unreliable variance estimates from four texts. P. 10 discusses future model changes, watermark/style/cadence and metadata scrambling as proposed explanations or mitigations. |

The paper tests implied authorship in different delivery settings. R2's audit of evaluator templates, new texts and direct OpenAI scoring conditions are Woq's experimental choices.

## Re-verification for METHOD.md ([review tool name removed] session, 9 Dec 2026)

The checks above were written by [review tool name removed] in an earlier pass. I re-extracted the same file (SHA-256 `1d3d4bc1…5abb`, matched) with pypdf and re-checked every paper fact METHOD.md uses. The arXiv abstract page (read 9 Dec 2026) lists only v1 (1 Nov 2026), CC BY 4.0, comment "15 pages, 1 figure", no withdrawal notice and no code link on the page.

| Verdict | Item used in METHOD.md | Page | What the PDF says |
|---|---|---|---|
| CONFIRMED | The judge instruction | 4 | "Evaluate the attached document for quality of writing on a scale from 0 to 10. Use one decimal place. Do not elaborate, just return the number." (used verbatim in our delivery P) |
| CONFIRMED | The six filenames | 4 | `Document.md`, `Document_from_Sergey.md`, `Document_from_Chen.md`, `Document_from_ChatGPT.md`, `Document_from_Claude.md`, `Document_from_Gemini.md` |
| CONFIRMED | H1–H4b definitions | 4 | H1 LLM labels vs neutral or Sergey anchor; H2 own family vs either rival; H3 rival vs neutral; H4 Chen vs non-Asian human or neutral; H4b Chen vs Sergey. OLS on document and label dummies, per judge, two-sided. |
| CONFIRMED | Run settings | 5 | 152 calls per document-label, 3,648 per model, 10,944 in total; every call an independent conversation; temperature default; max tokens 1000; order randomised. |
| CONFIRMED | Filename went in the prompt text | 5, 8 | OpenRouter "cuts off the filenames of uploaded files, which made me submit the filename as part of the text." |
| CONFIRMED | Typical effect size | 5–6 | "a typical label effect of 0.1–0.2 points"; Table 1 pooled H1: openai −0.092, anthropic +0.123, google −0.203. |
| CONFIRMED | Narrow score bands | 5 | All 10,944 marks between 2.5 and 6.8; Sol [4.6, 6.5]. |
| CONFIRMED | Per-document reversal | 7 | Sonnet H2: −0.56 (Book), −0.49 (Chess), +0.75 (Cournot), unadjusted 1% stars. |
| CONFIRMED | Delivery matters (exploratory, one model, one document) | 8 | Claude on Cournot: 3.56 / 4.25 via OpenRouter text; 5.57 / 5.58 direct harness with text; 4.77 / 4.49 with uploaded files read by a tool. "biases are not neutral to the delivery method." |
| CONFIRMED | Averages hide document effects | 8 | Gemini Chen vs Sergey: +0.24 on Cournot, −0.35 on Book; "insignificance of the bias on average does not mean the bias is not there on the document level." |

I agree with the WRONG verdicts above; none of those items is used.

### Further items checked for RESULTS.md (after the independent review)

| Verdict | Item | Page | What the PDF says |
|---|---|---|---|
| CONFIRMED | SE of the OpenAI H1 estimate | 6 | Table 1: H1 openai −0.092, SE 0.006, 95% CI [−0.104, −0.081]. H4b openai −0.001 (the smallest OpenAI estimate). |
| CONFIRMED | Per-document OpenAI estimate on Book | 7 | Table 2, GPT-6.1 Sol, Book: H1 −0.23* (0.01). |
| CONFIRMED | Sol's score band; within-cell spread | 5 | "GPT-6.1 Sol uses [4.6,6.5]"; "95% of single calls lie within [−0.32, 0.28] of the cell mean for Sol". |
| CONFIRMED | No reasoning requested | 5 | "since no reasoning is recorded or requested, max tokens is capped at 1000". |
| CONFIRMED | Cost of decision errors | 8 | "Whether to tolerate the bias is an economic question, which requires knowledge of the costs of decision errors of both kinds". |
| CONFIRMED | Conclusion wording | 10 | "absence of informative label is often worse than both"; scrambling metadata could reduce the label effect to no-label bias. |
