# Technical Notes

## Prompt Design Philosophy

The prompts in `src/geolocator/prompts.py` deliberately mirror the reasoning process used by strong human GeoGuessr players and OSINT practitioners:

1. Observe low-level visual features first (vegetation, architecture, road markings).
2. Combine them into higher-level geographic hypotheses.
3. Rank candidates and explicitly state confidence.

This structured output makes it easier to parse results programmatically later and reduces pure hallucination compared with open-ended "where is this?" prompts.

## Model Choice

As of late 2026, frontier vision-language models (Claude Sonnet / Opus, GPT-4o / o-series, Gemini, Qwen-VL) already provide useful country-to-city level estimates on many outdoor photos without any specialized fine-tuning. Specialized models trained on large geotagged corpora (CLIP-based retrieval systems, hierarchical classifiers, etc.) still lead on fine-grained street-level accuracy and on harder rural scenes.

This repository currently prioritizes the flexible VLM approach because it requires no large local model downloads and is easy to experiment with.

## Future Directions

- Add support for local open-weight VLMs
- Implement a simple CLIP + retrieval baseline once a reference database is available
- Evaluation harness against public benchmarks (IM2GPS3k, etc.)
- Confidence calibration and multi-model ensembling
- Optional agentic loop with map / Street View verification tools
