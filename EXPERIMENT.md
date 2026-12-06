# A reproducible comparison

1. Choose several representative tasks and write an explicit pass/fail rubric for each before seeing the outputs.
2. Run a baseline and a candidate on the same tasks, model, settings, and tools. Alternate order and repeat runs when feasible.
3. Record actual input and output token counts for the entire workflow, including agent calls and setup. Record the measurement source and whether cached tokens or hidden reasoning are included.
4. Review answers consistently, preferably without knowing the variant. Enter each result into a copy of `examples/sample.csv` and run `python usage_toolkit.py results.csv`.
5. Report pass counts, unmatched runs, sample size, and limitations alongside token changes. Do not infer subscription savings from token counts.

If exact counts are unavailable in your Claude interface, do not fabricate them. This tool is useful only with measured data; preserve your notes and compare quality or elapsed time separately.
