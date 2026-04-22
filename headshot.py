"""Generate a LinkedIn-ready professional headshot from a casual photo.

Uses OpenAI's gpt-image-1 via the /v1/images/edits endpoint. The output will
resemble the subject but is not guaranteed to preserve exact facial identity
-- review before posting.
"""

import argparse
import base64
import io
import sys
from pathlib import Path

from openai import OpenAI
from PIL import Image

DEFAULT_PROMPT = (
    "Professional LinkedIn headshot of the woman with long light-brown hair "
    "wearing a pink pleated top on the left side of the photo. Reframe as a "
    "tight shoulders-and-head portrait of only her -- remove all other people "
    "and the outdoor background. Replace the background with a soft, neutral "
    "studio backdrop (light gray or muted blue). She is wearing a simple "
    "professional blazer over the pink top. Warm, even, natural studio "
    "lighting. Sharp focus on her face. Photorealistic, high resolution, "
    "suitable for a LinkedIn profile photo. Preserve her facial features, "
    "hair color, eye color, and skin tone exactly as in the source image."
)


def to_png_bytes(path: Path, crop_box: str | None) -> bytes:
    img = Image.open(path).convert("RGBA")
    if crop_box:
        parts = [int(n) for n in crop_box.split(",")]
        if len(parts) != 4:
            raise ValueError("--crop-box must be four comma-separated ints: x,y,w,h")
        x, y, w, h = parts
        img = img.crop((x, y, x + w, y + h))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", required=True, type=Path, help="Path to source photo")
    ap.add_argument("--output", required=True, type=Path, help="Where to write the generated PNG")
    ap.add_argument("--prompt", default=DEFAULT_PROMPT, help="Override the default headshot prompt")
    ap.add_argument("--crop-box", help="Pre-crop the source: 'x,y,w,h' in pixels")
    ap.add_argument("--size", default="1024x1024", choices=["1024x1024", "1024x1536", "1536x1024"])
    args = ap.parse_args()

    if not args.input.is_file():
        print(f"error: input not found: {args.input}", file=sys.stderr)
        return 1

    png = to_png_bytes(args.input, args.crop_box)

    client = OpenAI()
    resp = client.images.edit(
        model="gpt-image-1",
        image=("input.png", png, "image/png"),
        prompt=args.prompt,
        size=args.size,
        quality="high",
        n=1,
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(base64.b64decode(resp.data[0].b64_json))
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
