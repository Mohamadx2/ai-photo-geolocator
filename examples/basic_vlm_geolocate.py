#!/usr/bin/env python3
"""
Basic example: estimate location of a photo using a vision-language model.

Usage:
    python examples/basic_vlm_geolocate.py path/to/photo.jpg
    python examples/basic_vlm_geolocate.py path/to/photo.jpg --provider openai
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Allow running from repository root
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from geolocator.prompts import SYSTEM_PROMPT, build_user_prompt
from geolocator.vlm_client import geolocate


def main() -> None:
    parser = argparse.ArgumentParser(description="Estimate photo location with a VLM")
    parser.add_argument("image", type=str, help="Path to the image file")
    parser.add_argument(
        "--provider",
        choices=["anthropic", "openai"],
        default="anthropic",
        help="Which VLM provider to use (default: anthropic)",
    )
    parser.add_argument(
        "--extra",
        type=str,
        default="",
        help="Optional extra instructions to append to the prompt",
    )
    args = parser.parse_args()

    image_path = Path(args.image)
    if not image_path.is_file():
        print(f"Error: file not found: {image_path}", file=sys.stderr)
        sys.exit(1)

    print(f"Analyzing {image_path} with provider={args.provider} ...\n")

    user_prompt = build_user_prompt(args.extra)
    result = geolocate(
        image_path=image_path,
        system_prompt=SYSTEM_PROMPT,
        user_prompt=user_prompt,
        provider=args.provider,
    )

    print(result)


if __name__ == "__main__":
    main()
