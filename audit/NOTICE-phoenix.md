# Notice: Phoenix evals prompt templates in this folder

Four files in `audit/` contain the prompt template of the `ConcisenessEvaluator` from **arize-phoenix-evals 3.10.0** (Arize AI, https://github.com/Arize-ai/phoenix):

- `phoenix-outer-Amber.request.json`
- `phoenix-outer-Cobalt.request.json`
- `phoenix-mapped-Amber.request.json`
- `phoenix-mapped-Cobalt.request.json`

Each is the request body the evaluator built, captured offline by `audit_inputs.py`. The template appears as the evaluator rendered it: the example's input and output (and, in the `mapped` files, the metadata markers) are filled into its placeholders. The template text itself is not changed.

**That template text is licensed under the Elastic License 2.0 (ELv2), not CC BY 4.0.** The full terms are in `LICENSE-ELv2.txt` in this folder, copied byte for byte from the licence file shipped in the arize-phoenix-evals 3.10.0 package. The rest of each file (the request structure, model id and the captured markers) and every other file in `audit/` are covered by this repository's `LICENSE-DATA` (CC BY 4.0), except the openevals template text described in `NOTICE-openevals.md`.

The package's own notice, reproduced as shipped (`IP_NOTICE` in arize-phoenix-evals 3.10.0):

```text
Copyright 2024 Arize AI, Inc. All Rights Reserved.

Portions of this code are patent protected by one or more of U.S. Patent Nos. 11,315,043 and 11,615,345. The patent protection includes, but is not limited to, functionality enabled by executing the portions of the code, a device or a system executing the portions of the code, a memory storing the portions of the code, etc.

This software is licensed under the terms of the Elastic License 2.0 (ELv2). See LICENSE.
```
