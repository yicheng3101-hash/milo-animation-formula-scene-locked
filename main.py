#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (UTF-8, 1-1000 chars).
Stdlib only; no network, no dependencies.
"""

import os

ENTRY = (
    "SCENE-LOCKED MILO FORMULA \u2014 run it scene by scene, never re-roll. "
    "1 SHEET: 'Milo, small orange tabby, big green eyes, blue knitted scarf' "
    "+ seed 421337 + milo-ref.png (FaceID 0.75) \u2014 identical in S1, S2, S3. "
    "2 TEMPLATE: '[sheet], [action], Pixar-style 3D, 9:16, 24fps, rain, lantern glow'. "
    "3 CHAIN: ComfyUI + SDXL/PixarXL + AnimateDiff v3 (16f, CFG 7, 28 steps) + ElevenLabs + Resolve. "
    "4 SOUND: rain -18dB and lantern hum 120Hz -24dB never stop; one piano bed 72bpm C major; "
    "one voice per character. "
    "5 LOOK: 720x1280, one LUT 'Rain Gold', cold teal rain vs warm gold light, handheld push-in 0.35. "
    "6 STEPS: lock sheet/seed/ref \u2192 still \u2192 animate from last frame \u2192 voice+SFX \u2192 QC "
    "frame 1 vs last frame (drift \u2192 FaceID +0.1, re-run). "
    "S1: rainy street, lantern dark, Milo enters, wide shot. "
    "S2: lantern ignites gold, rain becomes sparks, slow push-in. "
    "S3: Milo shares light under one umbrella, close-up on the glow. "
    "Every scene starts on the last frame of the last."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    # Verified locally: 960 chars / 974 bytes, sha256 9e403c73... (see BUNDLE-STATUS.md).
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
