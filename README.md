# AI Photo Geolocator

**Estimate the geographic location of any photo from visual content alone.**  
No GPS data, no EXIF metadata, no reverse image search required.

This project demonstrates modern AI approaches to *image geolocation* (also called visual geolocation or photo geoguessing). It combines computer vision techniques with large vision-language models (VLMs) to analyze architectural styles, vegetation, terrain, road markings, vehicles, signage, lighting, and cultural cues.

## Why This Matters

Traditional location data in photos is easily stripped. AI models can still recover approximate (and sometimes precise) locations purely from pixels. This capability has legitimate uses in journalism, open-source intelligence (OSINT), historical research, and accessibility — and also raises important privacy considerations.

## Features (Planned / Current)

- Pure pixel-based location estimation
- Support for general-purpose VLMs (Claude, GPT-4o, Gemini, Qwen-VL, etc.) via API
- Structured chain-of-thought reasoning prompts modeled after expert GeoGuessr strategies
- Confidence scoring and ranked candidate locations
- Optional hierarchical prediction (continent → country → region → city)
- Extensible architecture for specialized models (CLIP-based retrieval, hierarchical classifiers)

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/Mohamadx2/ai-photo-geolocator.git
cd ai-photo-geolocator
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set API keys

Create a `.env` file:

```
ANTHROPIC_API_KEY=your_key_here
# or OPENAI_API_KEY=...
# or GOOGLE_API_KEY=...
```

### 4. Run a basic example

```bash
python examples/basic_vlm_geolocate.py path/to/your/photo.jpg
```

## Technical Approaches

| Approach | Description | Strengths |
|----------|-------------|-----------|
| **VLM Reasoning** | Prompt a vision-language model to analyze visual cues step-by-step | Flexible, explainable, improves rapidly with model quality |
| **Classification** | Predict geographic cells (S2 / hierarchical regions) | Fast inference once trained |
| **Retrieval** | Embed photo and find nearest neighbors in a geotagged database | High precision when reference data is dense |
| **Hybrid / Agentic** | Combine VLM + tool use (maps, Street View verification) | Highest accuracy in practice |

## Project Structure

```
ai-photo-geolocator/
├── README.md
├── requirements.txt
├── .env.example
├── src/
│   └── geolocator/
│       ├── __init__.py
│       ├── prompts.py          # Structured GeoGuessr-style prompts
│       ├── vlm_client.py       # Clients for major VLMs
│       └── utils.py
├── examples/
│   └── basic_vlm_geolocate.py
└── docs/
    └── technical_notes.md
```

## Accuracy Expectations

Performance depends heavily on the photo:

- **Landmarks & distinctive urban scenes**: Often city-level or better
- **Typical streets in well-photographed regions**: Frequently within 1–25 km
- **Rural landscapes / generic scenes**: Country or large-region level
- **Indoor / selfie-heavy images**: Generally unreliable

Leading specialized systems (2026) report roughly 50–67% of predictions within 1 km on public benchmarks such as IM2GPS3k for outdoor street-level imagery, with much higher country-level accuracy.

## Privacy & Ethics

This technology is dual-use. The same methods that help investigators can also be used to infer locations from publicly shared photos. Use responsibly. Do not use this project to track or identify individuals without consent.

## Related Research & Tools

- PIGEON / PIGEOTTO (Stanford, CVPR 2024)
- GeoCLIP and other CLIP-based geographic models
- Commercial systems: GeoInfer, GeoAxis, Oceanir, Raven, etc.
- Classic work: PlaNet, Im2GPS, hierarchical GeoEstimation models

## Contributing

Contributions are welcome — especially improved prompts, support for additional models, evaluation scripts, and better documentation of failure modes.

## License

MIT License (see LICENSE file).

---

**Disclaimer**: Location predictions are estimates only. Always verify critical results independently.
