"""Structured prompts for vision-language model geolocation."""

SYSTEM_PROMPT = """You are an expert at visual geolocation, similar to a top-tier GeoGuessr player and OSINT analyst.
Your task is to estimate where a photograph was taken using only the visual information present in the image.
Do not invent details that are not visible. Be precise about what you observe and how confident you are.
"""

ANALYSIS_PROMPT = """Analyze the provided image carefully and estimate its geographic location.

Follow this structured reasoning process:

1. **Environment & Climate**
   - Terrain, vegetation type, climate indicators, season cues, soil/rock appearance

2. **Built Environment**
   - Architectural style, building materials, roof types, window styles, infrastructure quality

3. **Transportation & Infrastructure**
   - Road markings and color, lane markings, sidewalks, poles, power lines, vehicle types and plates (if visible)

4. **Language, Signage & Culture**
   - Scripts/alphabets, language on signs, commercial brands, cultural markers

5. **Lighting & Sky**
   - Sun angle / shadow direction (if useful), sky conditions, time-of-day clues

6. **Synthesis**
   - Rank the most likely locations from most to least probable
   - Give approximate coordinates when possible
   - State your confidence level (low / medium / high) and the main supporting evidence

Output format (use exactly these sections):

**Observations**
- Bullet list of key visual clues

**Reasoning**
- Step-by-step synthesis

**Top Candidates**
1. Place name / region – approximate lat,lon – confidence – key evidence
2. ...
3. ...

**Best Estimate**
- Primary location with coordinates if possible
- Confidence radius or qualitative confidence
"""

def build_user_prompt(extra_instructions: str = "") -> str:
    prompt = ANALYSIS_PROMPT
    if extra_instructions:
        prompt += f"\n\nAdditional instructions:\n{extra_instructions}"
    return prompt
