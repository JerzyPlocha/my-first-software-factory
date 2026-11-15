# Self-check questions

Answer each question from memory first, in your own words. Only then open the answer.
Learning files: [curriculum](curriculum.md) · [fundamentals](software-factory-fundamentals.md) · [lessons and mistakes](lessons-learned.md) · [decisions and journal](decision-log.md) · [setup and recipe](setup-guide.md) · [tips](tips-and-shortcuts.md) · [troubleshooting](troubleshooting.md) · [self-check](self-check-questions.md) · [SSSF README po polsku](README-translated.md)

### question-1 · Why did "reply with a one-line summary" cost three times as many tokens as "list the top-level directories"?
<details><summary>Answer</summary>

It read four files, one of them large, in turn 3. That file's text was re-sent in every later turn,
so tokens billed grew to 93,551. Listing directories only produced short `ls` outputs (31,191 tokens).
See [lesson-1](lessons-learned.md#lesson-1).
</details>

### question-2 · In the SSSF demo output, which lines came from SSSF's Python script and which from the model?
<details><summary>Answer</summary>

The numbered phase lines ("▶ 01 request … ✓ request", "▶ 02 prompt") and the run summary were printed by
SSSF's script `adws/adw_prompt.py`. The model produced only the content of the envelope: the summary sentence
and the findings file. See [lesson-2](lessons-learned.md#lesson-2).
</details>

### question-3 · A run fails with 0 tokens. Another fails after 40,000 tokens. Where do you look first in each case?
<details><summary>Answer</summary>

0 tokens: the model was never called, so look at the factory code and the setup (files, keys, paths).
40,000 tokens: the agent worked, so look at its envelope, the prompt, the inputs it read, and the model's choices.
See [lesson-3](lessons-learned.md#lesson-3).
</details>

### question-4 · Which factory metrics could you answer from the `just sessions` lines?
<details><summary>Answer</summary>

cost-within-budget: the cost is there, the budget is not set yet.
steps-recorded: partly; each run has a status and an event file.
recent-runs-reliable: in spirit, 2 of the last 3 runs succeeded, but the metric only applies from roadmap step 7.
acceptance-tests-pass, human-edits-absent, writes-within-boundaries, time-within-budget: no; the demo has no tests,
no application, no write list and no time budget in that output.
</details>

### question-5 · The SSSF installer suggested copying the sample environment file and pasting your key. Why was that wrong here?
<details><summary>Answer</summary>

It had nothing to do with the error (the missing `models.json`), and it would have put a secret into a file
inside a project folder, although Pi already held the key outside every repository.
See [mistake-10](lessons-learned.md#mistake-10).
</details>

### question-6 · To make SSSF's scout use a Claude model, which file do you change, and do you need a new key?
<details><summary>Answer</summary>

The roster `adws/adw_sssf_config/sssf.config.yaml`: give the scout a `model:` line with a Claude model id that
`pi --list-models claude` shows under `openrouter`. No new key: the OpenRouter key reaches Claude models too.
`~/.pi/agent/models.json` is only for models or providers Pi doesn't know already.
See [lesson-5](lessons-learned.md#lesson-5).
</details>

### question-7 · What is the difference between a diagram and a schema?
<details><summary>Answer</summary>

The diagram is the input file the learner makes in draw.io. The schema is the concept model the app builds
and stores from it: concepts, relationships and questions. Application metrics are answered about the schema.
</details>

### question-8 · What is an envelope, and which fields does every envelope have?
<details><summary>Answer</summary>

SSSF's typed result that every agent must return: `status` (success or fail), `summary`, `artifacts`,
`notes_for_next_agent`, plus fields per role. See software-factory-principle-4 typed-validated-results-handed-between-steps in
[software-factory-fundamentals.md](software-factory-fundamentals.md#software-factory-principle-4).
</details>

### question-9 · Why can structure metrics be gamed, and what protects against it?
<details><summary>Answer</summary>

They check form, not meaning: "relates-to" on every arrow passes relationships-named. Protection is an
independent judge, separate from the builder, scoring meaning against a rubric. See [lesson-8](lessons-learned.md#lesson-8).
</details>

### question-10 · What three things make factory runs repeatable and comparable?
<details><summary>Answer</summary>

A fixed, versioned input (a tag), a fresh workspace per run, and a run record per run that names the spec
version. See [lesson-10](lessons-learned.md#lesson-10).
</details>

### question-11 · Tokens billed versus context filled: which one drives cost, and which one hurts quality?
<details><summary>Answer</summary>

Tokens billed drive cost; they grow with every turn. Context filled is how full the model's window is;
when it gets full, the agent compresses and loses detail.
</details>

### question-12 · Why is a `.drawio` file a better input than a `.png`?
<details><summary>Answer</summary>

`.drawio` stores boxes, arrows and labels as data, so they can be read exactly without AI. A `.png` is pixels;
reading it needs a vision model, which is slower, costs money and makes mistakes.
</details>

### question-13 · What could have gone wrong if the planner had kept `writes: [specs/]`?
<details><summary>Answer</summary>

Its own write list unlocks protected paths, so it could have edited the scenarios in `specs/features/` and made the
factory "pass" against a changed test. See [lesson-15](lessons-learned.md#lesson-15).
</details>

### question-14 · The build phase showed "artifacts_exist 0 checked". Why was the run still trustworthy?
<details><summary>Answer</summary>

That gate checked nothing, because the builder declared no files. The acceptance tests, run as code, were the real
check, and rerunning them independently confirmed it. See [lesson-16](lessons-learned.md#lesson-16) and
[lesson-17](lessons-learned.md#lesson-17).
</details>

### question-15 · Which of the six recipe steps is the human's real work, and why?
<details><summary>Answer</summary>

Step 1, the spec: `AGENTS.md`, the needs and the failing acceptance tests. Everything after it is about 20 minutes of
routine. Tests steer the factory. See [setup-9](setup-guide.md#setup-9) and [lesson-17](lessons-learned.md#lesson-17).
</details>
