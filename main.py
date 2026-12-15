"""Lock the Character, Lock the Look.

Writes one dense, reusable AI video formula (at most 1000
characters) that keeps an animated character recognisable
in every shot, to /output/entry.txt.
"""

import os

# The formula is numbered so another creator can run it
# end to end: lock sheet first, then a shot template with
# the anchor block pasted verbatim, continuity rules for
# seed and references, one fixed voice profile for sound
# and lip-sync, and a QC pass before export.
# The troubleshooting rule matters most in practice:
# when a shot drifts, regenerate from the reference
# frame, never from the drifted shot itself, because
# drift compounds when each shot copies the last one.

LINE = (
    "1) Lock sheet: front/side/3-4 views, expression + pose grid; "
    "anchors: face shape, hair silhouette, outfit, palette hex, "
    "proportions, one signature prop. 2) Every shot prompt: [anchor "
    "block verbatim] + action, setting, camera (lens/angle/move), "
    "lighting, style tags; negative: different face/hair/outfit, extra "
    "fingers, morphing, text. 3) Continuity: same seed family, "
    "first/last-frame refs, character LoRA/adapter if supported, fixed "
    "wardrobe/prop/background bible; match eyeline, screen direction, "
    "light direction across cuts. 4) Sound: one voice profile (age, "
    "accent, pace, pitch), generate all lines in one pass, lip-sync to "
    "dialogue, room tone + music bed at -18 LUFS, SFX on action beats. "
    "5) QC: upscale, interpolate to 24fps, deflicker, check anchors "
    "frame-by-frame, export H.264, sRGB, captions. Fix drift: "
    "strengthen anchor block, lower motion, regenerate from reference "
    "frame, never from a drifted shot."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
