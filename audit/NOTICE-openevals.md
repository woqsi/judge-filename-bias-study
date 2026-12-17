# Notice: openevals prompt templates in this folder

Six files in `audit/` contain the prompt template and response schema of `create_llm_as_judge` with its `CONCISENESS_PROMPT`, from **openevals 0.2.6** (LangChain, Inc.):

- `openevals-outer-Amber.request.json`
- `openevals-outer-Cobalt.request.json`
- `openevals-mapped-Amber.request.json`
- `openevals-mapped-Cobalt.request.json`
- `openevals-nested-Amber.request.json`
- `openevals-nested-Cobalt.request.json`

Each is the request body the evaluator built, captured offline by `audit_inputs.py`. The template appears as the evaluator rendered it: the example's input and output (and, in the `mapped` and `nested` files, the metadata markers) are filled into its placeholders. The template text itself is not changed.

**That template and schema text is licensed under the MIT licence of openevals, not CC BY 4.0.** Its copyright and permission notice is in `LICENSE-openevals-MIT.txt` in this folder, copied byte for byte from the licence file shipped in the openevals 0.2.6 package. The rest of each file (the request structure, model id and the captured markers) and every other file in `audit/` are covered by this repository's `LICENSE-DATA` (CC BY 4.0), except the Phoenix evals template text described in `NOTICE-phoenix.md`.
