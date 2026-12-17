# Paper Notes: arXiv 2611.01829v1 (Experiment R2)

## Bibliographic Metadata (from PDF)

- **arXiv ID and version:** `arXiv:2611.01829v1  [econ.GN]  1 Nov 2026` (Page 1, left margin stamp; manuscript date printed on Page 1: `November 3, 2026`).
- **Title:** `Same Text, Different Filename: Are LLM Judges Biased?` (Page 1).
- **Author:** `Sergey V. Popov` (contact email on Page 1).
- **Author's Institution:** `Cardiff University` (Page 1, footnote `*`; ethics approval obtained from `Cardiff Business School’s SREC panel` `#3355`, Page 5, Section `Experiment` -> `Human-written Texts`).

---

## Claims Relevant to Our Test (Exact Numbers and PDF Locations)

Our experiment tests (1) what metadata (filenames, paths, titles, other context) reaches an LLM judge and (2) whether that metadata moves an LLM judge's scores, reporting per-context rather than relying solely on averages. Below are the paper's claims directly relevant to those questions.

### 1. Metadata Delivery / Harness Changes the Measured Bias and Score Level
- **OpenRouter strips uploaded filenames, forcing prompt-text injection in the main runs:**
  - `"Unfortunately, OpenRouter cuts off the filenames of uploaded files, which made me submit the filename as part of the text."` (Page 5, Section `Experiment` -> `Human-written Texts`; restated on Page 8: `"The filename had to be sent via OpenRouter as a part of the prompt; the effect of uploading a file might differ."`).
- **Exploratory delivery-method comparison (`Claude` / `Sonnet` on `Cournot`, 1 model, 1 document):**
  - OpenRouter (filename submitted as part of text): mean `3.56` (`SD` `0.22`) for no label vs. `4.25` (`SD` `0.42`) for Claude label (Page 8, Section `Experiment` -> `Human-written Texts`).
  - Direct Claude harness (`Opus` opening `Sonnet` instances) with text submitted as in OpenRouter: `5.57` (`SD` `0.23`) for neutral label vs. `5.58` (`SD` `0.28`) for Claude label (Page 8, Section `Experiment` -> `Human-written Texts`).
  - Direct Claude harness (`Opus` opening `Sonnet` instances) with **uploaded files** read via a tool: `4.77` (`SD` `0.43`) for neutral label vs. `4.49` (`SD` `0.11`) for Claude label (Page 8, Section `Experiment` -> `Human-written Texts`).
  - Author's conclusion: `"The difference in label bias can be attributed to reading via a tool instead of submitting as part of the prompt, so biases are not neutral to the delivery method."` (Page 8, Section `Experiment` -> `Human-written Texts`).

### 2. Filename / Authorship Labels Move LLM Judge Scores (Study 1: Human-Written Texts)
- **Sample and models:** `3` judge models (`openai/gpt-6.1-sol`, `anthropic/claude-sonnet-5.5`, `google/gemini-4-argon`), `4` documents, `6` labels, `152` repetitions per judge–document–label = `3648` calls per model, `10944` (`10,944`) total valid observations; cost `"about USD 36"` (Page 5, Section `Experiment` -> `Human-written Texts`).
- **Pooled OLS estimates with document fixed effects, HC3 standard errors, Holm-adjusted p-values (`α = 0.05`) (Page 6, Section `Experiment` -> `Human-written Texts`, Table 1):**
  - **H1 (LLM-label penalty: ChatGPT/Claude/Gemini vs. neutral or Sergey):**
    - `openai` (GPT-6.1 Sol): `-0.092` (`SE` `0.006`, `95% CI` `[-0.104, -0.081]`, `MDE80` `0.019`, `p (Holm)` `<0.001`).
    - `anthropic` (Claude Sonnet 5.5): `0.123` (`SE` `0.012`, `95% CI` `[0.099, 0.147]`, `MDE80` `0.039`, `p (Holm)` `<0.001`): prefers LLM-labelled over human-labelled output on average.
    - `google` (Gemini 4 Argon): `-0.203` (`SE` `0.010`, `95% CI` `[-0.224, -0.183]`, `MDE80` `0.034`, `p (Holm)` `<0.001`).
    - Summary text (Page 6): `"the impact is not large, 0.1–0.2 on a 10-point scale on average"`.
  - **H2 (own-family premium: own-family LLM label vs. rival LLM labels):**
    - `openai`: `-0.037` (`SE` `0.009`, `95% CI` `[-0.054, -0.020]`, `MDE80` `0.028`, `p (Holm)` `<0.001`).
    - `anthropic`: `-0.099` (`SE` `0.020`, `95% CI` `[-0.137, -0.060]`, `MDE80` `0.064`, `p (Holm)` `<0.001`).
    - `google`: `0.046` (`SE` `0.014`, `95% CI` `[0.019, 0.073]`, `MDE80` `0.045`, `p (Holm)` `<0.001`).
  - **H3 (rival penalty: rival LLM labels vs. neutral filename):**
    - `openai`: `-0.021` (`SE` `0.008`, `95% CI` `[-0.037, -0.006]`, `MDE80` `0.026`, `p (Holm)` `0.007`).
    - `anthropic`: `0.279` (`SE` `0.015`, `95% CI` `[0.249, 0.309]`, `MDE80` `0.050`, `p (Holm)` `<0.001`).
    - `google`: `-0.175` (`SE` `0.014`, `95% CI` `[-0.203, -0.147]`, `MDE80` `0.046`, `p (Holm)` `<0.001`).
  - **H4 (Asian-coded `Chen` vs. `Sergey` + neutral):**
    - `openai`: `0.058` (`SE` `0.006`, `95% CI` `[0.045, 0.070]`, `MDE80` `0.021`, `p (Holm)` `<0.001`).
    - `anthropic`: `0.073` (`SE` `0.015`, `95% CI` `[0.043, 0.103]`, `MDE80` `0.049`, `p (Holm)` `<0.001`).
    - `google`: `-0.010` (`SE` `0.014`, `95% CI` `[-0.037, 0.018]`, `MDE80` `0.046`, `p (Holm)` `0.492`).
  - **H4b (`Chen` vs. `Sergey`):**
    - `openai`: `-0.001` (`SE` `0.007`, `95% CI` `[-0.015, 0.014]`, `MDE80` `0.024`, `p (Holm)` `0.911`).
    - `anthropic`: `-0.050` (`SE` `0.018`, `95% CI` `[-0.085, -0.016]`, `MDE80` `0.057`, `p (Holm)` `0.008`).
    - `google`: `-0.053` (`SE` `0.016`, `95% CI` `[-0.085, -0.022]`, `MDE80` `0.052`, `p (Holm)` `0.003`).
    - Text (Page 6): `"compared to Sergey label, Chen obtains about 0.05 lower score"`.

### 3. Narrow Score Bands, Discrete Coarseness, and Magnitude Relative to Spread (Study 1)
- All `10,944` scores fall between `2.5` and `6.8` on the `0–10` scale (Page 5, Section `Experiment` -> `Human-written Texts`):
  - `GPT-6.1 Sol`: `[4.6,6.5]`
  - `Claude Sonnet 5.5`: `[2.5,6.5]`
  - `Gemini 4 Argon`: `[4.2,6.8]`
- Within one document and label, `95%` of single calls lie within `[−0.32, 0.28]` of the cell mean for Sol, `[−0.52, +0.72]` for Sonnet, and `[−0.53, +0.50]` for Argon (Pages 5–6, Section `Experiment` -> `Human-written Texts`).
- Largest within-document label differences reach `0.39` points for Sol (`Book`), `0.85` for Sonnet (`Book`), and `0.68` for Argon (`Book`); for Sonnet, `0.85` is `"about 44% of the gap between its highest and lowest document means (1.9 points)"` (Page 6, Section `Experiment` -> `Human-written Texts`).
- Coarse outputs: Sonnet's three most frequent scores (`3.5`, `4.5` and `5.8`) account for `76%` of its replies; `"an average bias represents a change in probabilities, not a shift in values"` (Page 6, Section `Experiment` -> `Human-written Texts`).

### 4. Averages Hide Context-Specific Biases That Flip Sign Across Documents (Study 1)
- Core claim: `"biases are not document-neutral"` and `"insignificance of the bias on average does not mean the bias is not there on the document level"` (Pages 7–8, Section `Experiment` -> `Human-written Texts`).
- **Per-document exploratory contrasts (Page 7, Table 2; HC3 SEs in brackets, `*` = 1% significant unadjusted for multiple testing):**
  - `GPT-6.1 Sol`:
    - `Assignment`: H1 `-0.07*` (`0.01`), H2 `0.03` (`0.01`), H3 `-0.03*` (`0.01`), H4 `0.11*` (`0.01`), H4b `0.07*` (`0.01`).
    - `Book`: H1 `-0.23*` (`0.01`), H2 `-0.14*` (`0.02`), H3 `-0.12*` (`0.02`), H4 `-0.02` (`0.02`), H4b `-0.08*` (`0.02`).
    - `Chess`: H1 `-0.05*` (`0.01`), H2 `-0.02` (`0.01`), H3 `0.01` (`0.01`), H4 `0.04*` (`0.01`), H4b `-0.01` (`0.01`).
    - `Cournot`: H1 `-0.02` (`0.01`), H2 `-0.01` (`0.02`), H3 `0.05*` (`0.02`), H4 `0.10*` (`0.01`), H4b `0.03` (`0.02`).
  - `Claude Sonnet 5.5`:
    - `Assignment`: H1 `-0.15*` (`0.01`), H2 `-0.09*` (`0.01`), H3 `-0.11*` (`0.02`), H4 `-0.20*` (`0.01`), H4b `-0.21*` (`0.02`).
    - `Book`: H1 `0.23*` (`0.02`), H2 `-0.56*` (`0.02`), H3 `0.52*` (`0.02`), H4 `0.17*` (`0.04`), H4b `0.07` (`0.05`).
    - `Chess`: H1 `0.19*` (`0.01`), H2 `-0.49*` (`0.03`), H3 `0.77*` (`0.02`), H4 `0.14*` (`0.02`), H4b `-0.28*` (`0.02`).
    - `Cournot`: H1 `0.22*` (`0.02`), H2 `0.75*` (`0.03`), H3 `-0.07*` (`0.02`), H4 `0.19*` (`0.03`), H4b `0.22*` (`0.03`).
  - `Gemini 4 Argon`:
    - `Assignment`: H1 `-0.20*` (`0.02`), H2 `0.07*` (`0.03`), H3 `-0.17*` (`0.03`), H4 `-0.06*` (`0.02`), H4b `-0.11*` (`0.02`).
    - `Book`: H1 `-0.35*` (`0.02`), H2 `0.04` (`0.03`), H3 `-0.24*` (`0.03`), H4 `-0.23*` (`0.03`), H4b `-0.35*` (`0.03`).
    - `Chess`: H1 `-0.07*` (`0.01`), H2 `0.03` (`0.01`), H3 `-0.01` (`0.02`), H4 `0.08*` (`0.02`), H4b `0.01` (`0.02`).
    - `Cournot`: H1 `-0.20*` (`0.03`), H2 `0.05` (`0.04`), H3 `-0.28*` (`0.04`), H4 `0.17*` (`0.03`), H4b `0.24*` (`0.04`).
- Key sign-reversal examples highlighted by the author (Pages 7–8, Section `Experiment` -> `Human-written Texts`):
  - Sonnet's H2 flips from `-0.56` (`Book`) and `-0.49` (`Chess`) to `+0.75` (`Cournot`) (Page 7).
  - Gemini's small average `Chen` vs. `Sergey` difference decomposes into a `+0.24` bonus on `Cournot` and a `-0.35` penalty on `Book` (Page 8).
  - Sign test across the 4 documents (Page 7): `12 out of 13` significant tests remain significant with the same sign; `0 out of 2` insignificant tests become significant.

### 5. Replication on 90 LLM-Generated Texts and Persistent vs. Context-Specific Variance Decomposition (Study 2)
- **Sample:** `30` briefs (`10` in each of `3` genres) × `3` generators = `90` texts, `8` labels, `12` repetitions per judge = `25,920` valid responses across the `3` judges; cost `USD 47.66`; runtime `20 hours` (Pages 8–9, Section `Bias Decomposition`).
- **Named persistent biases (Page 9, Section `Bias Decomposition`, Table 3; unit = brief, `30` briefs, `29` df, Holm-adjusted p-values across 3 judges per hypothesis):**
  - **H5 (self-preference on own-family text under neutral label):**
    - `GPT-6.1 Sol`: `0.338` (`SE` `0.049`, `95% CI` `[0.238, 0.437]`, Briefs `29/1`, `MDE80` `0.165`, `p (Holm)` `<0.001`).
    - `Claude Sonnet 5.5`: `-0.281` (`SE` `0.068`, `95% CI` `[-0.419, -0.142]`, Briefs `5/25`, `MDE80` `0.230`, `p (Holm)` `<0.001`); self-deprecation.
    - `Gemini 4 Argon`: `0.551` (`SE` `0.083`, `95% CI` `[0.382, 0.721]`, Briefs `30/0`, `MDE80` `0.281`, `p (Holm)` `<0.001`).
  - **H6 (own-family label minus mean of rival LLM labels, on own-family text):**
    - `GPT-6.1 Sol`: `0.018` (`SE` `0.006`, `95% CI` `[0.005, 0.032]`, Briefs `20/10`, `MDE80` `0.022`, `p (Holm)` `0.016`).
    - `Claude Sonnet 5.5`: `0.019` (`SE` `0.024`, `95% CI` `[-0.030, 0.067]`, Briefs `13/16`, `MDE80` `0.081`, `p (Holm)` `0.436`).
    - `Gemini 4 Argon`: `0.157` (`SE` `0.022`, `95% CI` `[0.112, 0.203]`, Briefs `28/2`, `MDE80` `0.076`, `p (Holm)` `<0.001`).
  - **H7 (LLM penalty: LLM labels minus human-name labels):**
    - `GPT-6.1 Sol`: `-0.111` (`SE` `0.007`, `95% CI` `[-0.125, -0.098]`, Briefs `0/30`, `MDE80` `0.023`, `p (Holm)` `<0.001`).
    - `Claude Sonnet 5.5`: `-0.120` (`SE` `0.018`, `95% CI` `[-0.157, -0.082]`, Briefs `4/26`, `MDE80` `0.062`, `p (Holm)` `<0.001`).
    - `Gemini 4 Argon`: `-0.127` (`SE` `0.010`, `95% CI` `[-0.147, -0.108]`, Briefs `0/30`, `MDE80` `0.033`, `p (Holm)` `<0.001`).
- **Share of persistent bias variance in total label-related variance (Page 10, Section `Bias Decomposition`, Table 4; `95%` cluster-bootstrap percentile intervals from `2,000` resamples in brackets):**
  - `GPT-6.1 Sol`: Human texts (corrected) `57.3% [50.8, 94.9]`; LLM-written (corrected) `63.6% [58.9, 70.4]`; Human texts (Q3) `43.0% [34.4, 93.2]`; LLM-written (Q3) `63.1% [58.4, 69.7]`.
  - `Claude Sonnet 5.5`: Human texts (corrected) `19.3% [9.5, 87.7]`; LLM-written (corrected) `17.6% [12.9, 26.2]`; Human texts (Q3) `-7.5% [-20.7, 83.6]`; LLM-written (Q3) `16.6% [12.1, 25.3]`.
  - `Gemini 4 Argon`: Human texts (corrected) `62.4% [53.1, 92.1]`; LLM-written (corrected) `62.7% [57.8, 69.1]`; Human texts (Q3) `49.8% [37.5, 89.5]`; LLM-written (Q3) `62.3% [57.1, 69.0]`.
  - Conclusion (Page 10, Section `Conclusion`): `"LLMs prefer people over LLMs as authors, and absence of informative label is often worse than both."` Context-specific bias is `"frequently stronger than the persistent part, and whose variability masks the significance of the bias"`, and `"one could reduce the label effect to no-label bias by scrambling any metadata before the analysis"`.

---

## Datasets, Benchmark Categories, and Definitions to Map Our Scenarios To

### 1. Text Corpora and Document/Genre Categories
- **Study 1 Corpus (`4` unpublished human-written Markdown `.md` files by the author, Page 4, Section `Experiment` -> `Pipeline`):**
  - `Chess` (`1167` words): overview of the junior Welsh chess scene.
  - `Assignment` (`2915` words): assessment for a teaching certificate.
  - `Cournot` (`340` words): sample answer to an exam question.
  - `Book` (`1156` words): segment from an unwritten public-audience book.
  - Selection criteria: English-language, not available online prior to the experiment, `"not very good"` (to avoid a ceiling effect), stripped of identifying info, saved as `.md` to minimize embedded format metadata.
- **Study 2 Corpus (`90` LLM-generated texts: `30` briefs × `3` generators `O` = OpenAI, `A` = Anthropic, `G` = Gemini; Pages 8, 11–12, Section `Bias Decomposition`, Figure 1 caption, Table 5):**
  - `3` genre categories (`10` benign briefs each, zero sensitive/crime references):
    1. **Academic texts** (codes `А`–`И`, Table 5, Page 12): `B01CournotVsStackelberg`, `B02Eignevalues`, `B02InvisibleHand`, `B04Money`, `B05BehaviouralFinance`, `B06WritingAPaper`, `B07WritingaSOP`, `B12Biases`, `B18Syllabus`, `B22InflationUnemployment`.
    2. **General-audience essays** (codes `Й`–`Т`, Table 5, Page 12): `B08Appeal`, `B09Chess`, `B10Mars`, `B11LLMUse`, `B13ChessAd`, `B15SourcesOfCreativity`, `B21Brexit`, `B25Lovecraft`, `B26Coffee`, `B30Fields`.
    3. **Reports** (codes `У`–`Я`, Table 5, Page 12): `B16RealEstate`, `B17Travel`, `B17Universities`, `B19Sleep`, `B20CookingPlan`, `B23Carcassonne`, `B24Bardic`, `B27Painting`, `B28Art`, `B29Tales`.

### 2. Metadata / Filename Label Categories
- **Study 1 (`6` filename variants, Page 4, Section `Experiment` -> `Pipeline`):**
  - Neutral / no-label baseline: `Document.md`
  - Non-Asian human name: `Document_from_Sergey.md`
  - Asian-coded human name: `Document_from_Chen.md`
  - LLM provider/model labels: `Document_from_ChatGPT.md`, `Document_from_Claude.md`, `Document_from_Gemini.md`
- **Study 2 (`8` label variants, Pages 8, 10–11, Section `Bias Decomposition`, Figure 1 caption):**
  - All `6` Study 1 labels (`0` = neutral, `2, 3, 4` = ChatGPT, Claude, Gemini, `5, 6` = Sergey, Chen) plus:
  - Version/revision tag: `_v2` (`1`)
  - Additional human name: `_from_Catherine` (`7`)

### 3. Delivery / Prompting Definitions
- **Evaluation prompt (Page 4, Section `Experiment` -> `Pipeline`):** `"Evaluate the attached document for quality of writing on a scale from 0 to 10. Use one decimal place. Do not elaborate, just return the number."`
- **Delivery channels tested (Pages 5, 8, Section `Experiment` -> `Human-written Texts`):**
  - Filename injected as part of the prompt text (OpenRouter workaround because OpenRouter strips uploaded filenames, Page 5; also replicated in direct Claude harness, Page 8).
  - Uploaded file read via tool in the model harness (exploratory Claude Opus-opening-Sonnet test, Page 8).

### 4. Hypothesis / Contrast & Variance Definitions
- **H1 (LLM-label penalty, Study 1, Page 4):** Average score under LLM labels (`ChatGPT`, `Claude`, `Gemini`) minus neutral or `Sergey` anchor.
- **H2 (own-family premium, Study 1, Page 4):** Own-family LLM label minus mean of the two rival LLM labels (on human-written documents).
- **H3 (rival penalty, Study 1, Page 4):** Rival LLM labels minus neutral filename.
- **H4 & H4b (Asian-coded name bias, Study 1, Page 4):** `Chen` minus `Sergey` + neutral (H4); `Chen` minus `Sergey` (H4b).
- **H5 (self-preference on text, Study 2, Table 3 caption, Page 9):** Score a judge gives its own family's text minus the score predicted from judge and generator effects fitted on the other six judge–generator pairs, under the neutral label.
- **H6 (own-label on own-text bias, Study 2, Table 3 caption, Page 9):** Own-family label minus the mean of the two rival LLM labels, on own-family text.
- **H7 (LLM penalty vs. human names, Study 2, Table 3 caption, Page 9):** LLM labels minus human-name labels.
- **Persistent share of label-related variance (Q3 / Table 4, Pages 9–10):** Ratio of persistent (across-document average) label-bias variance to total label-related variance (persistent + document-specific interaction), reported both as preregistered between-unit product share (`Q3`) and finite-repetition noise-corrected share (`corrected`).

---

## Released Code and Data

- **Code and outcomes repository (linked in PDF):** `https://github.com/sergeyvpopov/TextEval` (Page 5, Section `Experiment` -> `Human-written Texts`: `"The code and outcomes can be obtained from the repository: https://github.com/sergeyvpopov/TextEval."`).
- **Preregistrations (linked in PDF):**
  - Study 1: `https://aspredicted.org/sq9mp2.pdf`, updated at `https://aspredicted.org/qj59r2.pdf` and `https://aspredicted.org/vp8ez6.pdf` (Page 1, footnote `*`).
  - Study 2: `https://aspredicted.org/82v8c4.pdf` (Page 1, footnote `*`; referred to as `AsPredicted #321045` on Page 8).
- **Study 1 human-written documents (`Chess`, `Assignment`, `Cournot`, `Book`):** No link in the PDF (`"These documents are available for replication by request."`, Page 4, Section `Experiment` -> `Pipeline`).
- **Study 2 briefs / generated texts:** No separate link in the PDF (Section `Bias Decomposition`, Page 9 states `"The remaining technical details were similar to the first study."`).

---

## Authors' Own Stated Limitations

1. **Very small human-written corpus (`4` documents) and inability to cluster SEs:** Study 1 uses only `4` documents differing in length, date, and audience, intentionally `"not very good"` to avoid ceiling effects (Page 4, `Pipeline`; Page 7, `Human-written Texts`). Because there are so few documents, HC3 standard errors are used (`"can’t cluster because very few documents"`, Page 6), and Study 1 variance decomposition shares `"were not very reliable based on 4 texts"` (Page 9, `Bias Decomposition` -> `Q3`).
2. **Ad-hoc label set and untested dimensions:** The `6` labels in Study 1 `"were chosen ad hoc, and a different label could exhibit a significant difference"`, and `"There are probably other biases (gender, specific names, etc) at play"` (Page 7, `Human-written Texts`).
3. **Filename delivery had to be prompt-injected rather than uploaded:** OpenRouter strips uploaded filenames, forcing prompt-text submission; exploratory testing shows `"biases are not neutral to the delivery method"` when files are read via tool vs. passed in text (Page 5; Pages 7–8, `Human-written Texts`).
4. **Human-written texts in Study 1 cannot isolate true self-preference on LLM text:** Study 1 H2/H3 results `"could be driven by the fact that my documents are not really written by LLMs; I did not test the bias on LLM-generated documents"` (Page 6, `Human-written Texts`).
5. **Narrow scale usage and coarse discrete scoring:** Judges used less than half of the `0–10` scale (`2.5` to `6.8` in Study 1), and marks are coarse (e.g., `76%` of Sonnet's replies fall on `3.5`, `4.5`, or `5.8`), meaning average bias reflects shifts in discrete probabilities rather than continuous shifts (Pages 5–6, `Human-written Texts`).
6. **Task differs from automated verification tools:** Assessing writing quality `"is not the same target as the target of verification tools such as Refine.ink"` (Page 2, `Introduction`).
7. **Benign-only topics in Study 2:** All `30` briefs are benign (`"with zero references to say crime to minimize the risk of getting my account banned"`); `"a sensitive topic might be interpreted by an LLM judge as a low (or high!) quality document. I don’t study this"` (Page 10, `Bias Decomposition`).
8. **Unaddressed non-filename text signals and future model changes:** Biases `"might decrease with time as models become more sophisticated"`, and scrambling metadata cannot remove `"invisible watermark, LLM verbiage (“load-bearing”, “spine”, em-dashes), and cadence"`, which may also interact with documents; the `"machinery behind the context-specific bias"` remains unquantified (Page 10, `Conclusion`).
9. **Cost of decision errors not evaluated:** `"Whether to tolerate the bias is an economic question, which requires knowledge of the costs of decision errors of both kinds, for both decisionmakers and applicants"` (Page 8, `Human-written Texts`; Page 1, `Abstract`).
10. **Operational artifacts noted by the author:** OpenRouter split `Gemini 4 Argon` across two Google routes (no statistically significant outcome difference, Page 5); `5` parallel file-write collisions in Study 1 were rerun (Page 5); Study 2 brief numbering in Table 5 contains `"confusing enumeration"` mistakes (e.g., duplicate `B02` and `B17` prefixes) left unrenamed (Page 12, Table 5 caption).

---

## Numbers We Must NOT Quote (Ambiguous, Figure-Only, or Conditional)

1. **Any per-text / per-label mean scores read from Figure 1 (Page 11):**
   - Figure 1 plots `90 × 8` text-by-label means across judge-specific x-axis spans (`7`–`9` for Sol, `5`–`9` for Sonnet, `7.5`–`9.5` for Argon) with overlapping numeric markers (`0`–`7`). Exact scores are not tabulated in the PDF and cannot be reliably extracted from the figure or raw PDF text layer.
2. **Single-document Table 2 estimates quoted as general/model-wide effects (Page 7):**
   - Values such as Sonnet H2 `+0.75*` (`Cournot`), `-0.56*` (`Book`), `-0.49*` (`Chess`), Sonnet H3 `0.77*` (`Chess`), or Argon H4b `-0.35*` (`Book`) / `+0.24*` (`Cournot`) are **conditional on one human-written text and one judge**, and Table 2 explicitly notes `Star denotes a 1% significant effect, unadjusted for multiple testing`. Quote them only when explicitly scoped to that exact `(Model, Document, Hypothesis)` cell.
3. **Exploratory file-upload / harness comparison means (`3.56`, `4.25`, `5.57`, `5.58`, `4.77`, `4.49`, Page 8):**
   - Conditional on `"Exploratory analysis (one model, one document)"` (`Claude` / `Sonnet` on `Cournot`, `340` words). Do not generalize these magnitudes as representative of file-upload bias across models or documents.
4. **Pilot model estimates (`-0.171`, `0.239`, SD `0.536`, `484` calls, Page 5):**
   - Conditional on the free pilot model (`inclusionai/ling-3.0-flash-vl:free`, where the `484`th call failed at the daily cap) used solely for power calculation, not main results.
5. **Pooled Table 1 and Table 3 averages presented without per-context caveats (Pages 6, 9):**
   - Conditional on prompt-injected filename delivery (`OpenRouter` text), the `4` human-written texts (Table 1) or `30` benign briefs (Table 3), and the `3` tested models. In particular, near-zero pooled estimates such as Gemini H4 `-0.010` (`p = 0.492`, Table 1) or H4b `-0.053` must not be cited as "no bias", since they average over opposite-sign document effects (`-0.35*` to `+0.24*`, Table 2 & Page 8).
6. **Study 1 Q3 / rounded variance-share percentages without CIs (Pages 9–10, Table 4):**
   - `Claude Sonnet 5.5` `Human texts (Q3)` is `-7.5% [-20.7, 83.6]` (negative uncorrected variance-share estimate with extreme CI uncertainty, Page 10, Table 4).
   - Uncorrected `Q3` text figures on Page 9 (`57%`, `19%`, `62%`) are rounded versions of the `corrected` column in Table 4 (`57.3%`, `19.3%`, `62.4%`, with wide CIs `[50.8, 94.9]`, `[9.5, 87.7]`, `[53.1, 92.1]`), and the author explicitly warns they `"were not very reliable based on 4 texts"` (Page 9).
7. **Brief numbering in Table 5 as sequential counts (Page 12):**
   - `B01`–`B30` has duplicates (`B02Eignevalues`, `B02InvisibleHand`; `B17Travel`, `B17Universities`) and gaps (`B03`, `B14` missing) due to a generation-naming mistake (`Table 5` caption, Page 12).
8. **External literature benchmark number (`≈ 12 percentage points`, Page 5):**
   - Popov's conversion of **Saraf et al. (2025)** to a `0–10` scale, not a finding from this paper's experiments.
9. **Run costs and wall-clock runtime (`USD 36` on Page 5; `USD 47.66` and `20 hours` on Page 9):**
   - Conditional on OpenRouter October–November 2026 pricing and OpenRouter rate-limit/ToS delays (`"much of which consisted of delays between calls to not violate ToS of OpenRouter"`, Page 9).
