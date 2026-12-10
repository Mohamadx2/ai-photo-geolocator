"""Clients for major vision-language models."""

from __future__ import annotations

import base64
import os
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv

load_dotenv()


def encode_image(image_path: str | Path) -> str:
    """Return base64-encoded image data."""
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def get_media_type(image_path: str | Path) -> str:
    suffix = Path(image_path).suffix.lower()
    mapping = {
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".webp": "image/webp",
        ".gif": "image/gif",
    }
    return mapping.get(suffix, "image/jpeg")


def geolocate_with_anthropic(
    image_path: str | Path,
    system_prompt: str,
    user_prompt: str,
    model: str = "claude-sonnet-4-20250514",
    max_tokens: int = 2048,
) -> str:
    """Call Anthropic Claude with vision."""
    try:
        import anthropic
    except ImportError as e:
        raise ImportError("Install anthropic package: pip install anthropic") from e

    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not set in environment or .env")

    client = anthropic.Anthropic(api_key=api_key)
    media_type = get_media_type(image_path)
    b64 = encode_image(image_path)

    message = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system=system_prompt,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": media_type,
                            "data": b64,
                        },
                    },
                    {"type": "text", "text": user_prompt},
                ],
            }
        ],
    )
    return message.content[0].text


def geolocate_with_openai(
    image_path: str | Path,
    system_prompt: str,
    user_prompt: str,
    model: str = "gpt-4o",
    max_tokens: int = 2048,
) -> str:
    """Call OpenAI GPT-4o (or compatible) with vision."""
    try:
        from openai import OpenAI
    except ImportError as e:
        raise ImportError("Install openai package: pip install openai") from e

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not set in environment or .env")

    client = OpenAI(api_key=api_key)
    media_type = get_media_type(image_path)
    b64 = encode_image(image_path)

    response = client.chat.completions.create(
        model=model,
        max_tokens=max_tokens,
        messages=[
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{media_type};base64,{b64}"
                        },
                    },
                    {"type": "text", "text": user_prompt},
                ],
            },
        ],
    )
    return response.choices[0].message.content or ""


def geolocate(
    image_path: str | Path,
    system_prompt: str,
    user_prompt: str,
    provider: str = "anthropic",
    **kwargs,
) -> str:
    """Unified entry point."""
    provider = provider.lower()
    if provider in ("anthropic", "claude"):
        return geolocate_with_anthropic(image_path, system_prompt, user_prompt, **kwargs)
    elif provider in ("openai", "gpt"):
        return geolocate_with_openai(image_path, system_prompt, user_prompt, **kwargs)
    else:
        raise ValueError(f"Unsupported provider: {provider}. Use 'anthropic' or 'openai'.")
