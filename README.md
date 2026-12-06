# Claude Usage Toolkit

A small, local tool for comparing measured token usage and answer quality across prompts or skills. It makes no claim that any skill saves tokens, increases subscription limits, or improves answers. This independent project is not affiliated with Anthropic.

## Try it

Requires Python 3.9 or later; no packages or account needed.

```sh
python usage_toolkit.py examples/sample.csv
python -m unittest discover -s tests
```

The example data is fictional. Negative token change means the variant used fewer tokens in the matched runs. The sample also shows a quality failure: fewer tokens alone do not make an approach better.

## Compare your own runs

Create a CSV with columns `task,variant,run,input_tokens,output_tokens,passed`. Use `baseline` for the normal approach and a different variant name for each skill or instruction. Give each matched task and repeated run the same identifiers. Record actual input and output token counts from a source that provides them, and mark `passed` true or false against a consistent rubric. Do not enter guesses as measurements.

```sh
python usage_toolkit.py my-results.csv
python usage_toolkit.py my-results.csv --baseline normal
```

Each matched pair compares one baseline and one variant run for the same task and run ID. The reported percentage compares the sum of input plus output tokens across matched pairs. Unmatched runs are counted and excluded. The tool reports pass counts separately so a cheaper failed answer does not look like an improvement. It works entirely on your computer; it never uploads data.

## Measurement notes

- Use the same tasks, model, settings, tools and evaluation rubric. Repeat runs and alternate the order to reduce noise.
- Include all agent calls and setup/indexing costs if your question is about whole-workflow usage. Token counts from a single response do not include hidden or unreported work.
- Token counts are not the same as money: models may charge differently for input, output and cached tokens. Claude subscription allowances are not a simple public token counter, so this tool cannot predict remaining messages or savings on a plan.
- Claude Desktop may not show exact token counts. If you cannot obtain reliable counts, record outcomes and task completion time instead; do not invent numbers. API or other sources with usage reports can provide counts when available.
- Include representative tasks and assess quality independently where possible. Small samples and provider changes can invalidate broad conclusions.

## Contributing

Issues, documentation improvements and reproducible measurements are welcome. Please remove private prompts, files, credentials and personal data before sharing results. Describe the model, conditions, measurement source and limitations.

## License

MIT; see [LICENSE](LICENSE).
