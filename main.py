"""Best AI Video Formula for Animation - Milo the Orange Cat and the Rain Lantern.

Writes the compact, repeatable AI animation formula to /output/entry.txt.
The formula locks character, sound and quality across every scene and applies
itself scene by scene to the bounty example story.
"""

from pathlib import Path

FORMULA = """MILO FORMULA: repeatable AI animation recipe.
CHAR LOCK: Milo=small orange tabby, big green eyes, blue knitted scarf. Seed 4242 + same ref image + same description in EVERY scene prompt.
TEMPLATE: "[CHAR] [ACTION] [SETTING], [LIGHT], [CAMERA], Pixar 3D, 9:16, 24fps, seed 4242"
FLOW: 1) sheet+ref. 2) storyboard 3 scenes. 3) Kling/Runway image-to-video, ref on. 4) upscale. 5) CapCut edit. 6) mix sound.
SOUND: one voice/char - Milo's warm meow, same voice file every scene. SFX soft rain loop. Music: one gentle piano track, -18dB under dialogue, same track all scenes.
QUALITY: 9:16, 24fps, Pixar 3D, soft warm light, motion 5, no shake; last frame of scene N = first frame of N+1.
SCENES: 1) Milo walks alone in gentle rain, lantern unlit, grey-blue. 2) Lantern lights warm gold, rain turns sparkles. 3) Milo shares light with friends under one big umbrella.
CARRY: seed+ref+voice+style never change; check each scene vs the sheet first."""


def main() -> None:
    # Gate: the bounty scorer accepts 1-1000 UTF-8 chars; refuse to write
    # an out-of-range formula rather than submit an invalid entry.
    if not 1 <= len(FORMULA) <= 1000:
        raise SystemExit(f"formula is {len(FORMULA)} chars, must be 1-1000")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(FORMULA, encoding="utf-8")
    print(f"wrote {out} ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
