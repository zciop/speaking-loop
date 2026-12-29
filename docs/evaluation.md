# Transfer evaluation

The seed set contains 300 author-labelled cases across ten language/script variants and twelve novel tasks. Labels are not independently reviewed; this is not a proficiency or generalization benchmark.

Run with local Ollama:

```sh
python -m scripts.eval_transfer --output transfer-report.json --strict
```

Provisional gates: complete unique seed set, accuracy and positive recall >=85%, false acceptance <=5%, uncertainty <=10%, zero execution errors, each language accuracy >=75% and false acceptance <=10%. Strict mode exits 1 if any gate fails. Report includes per-language and per-task metrics and case latency.

No live result is claimed by fixture tests. Native review, held-out cases, repeated runs and real learner validation remain required before release.

Use `--checkpoint transfer-checkpoint.json` to save after each case and resume with the same command. Execution errors are retried; completed cases are retained. Use a fresh checkpoint after changing model weights, prompt or evaluator code, even when the model name is unchanged. Keep checkpoint and output paths distinct. Run only one process per checkpoint.

The CLI checks Ollama's installed model list before running and records the model digest and evaluator/runner source hashes. Connection or model lookup failures exit 2 without running the benchmark. This does not prove inference quality or detect a model changed during a run.

## Compare runs

`python -m scripts.compare_transfer before.json after.json`

Comparison requires complete matching seed cases and recomputes metrics from outcomes. Positive accuracy delta is improvement; positive false-accept delta is deterioration. Regression and improvement IDs are included. Report provenance is descriptive, not authenticated proof of live inference.
