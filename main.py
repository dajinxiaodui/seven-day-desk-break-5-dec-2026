#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan: writes the plan text to /output/entry.txt.

One short routine per day, 5 minutes or less, no equipment, all doable
at a desk. Every move is gentle and slow; stop any move that hurts and
breathe normally throughout. Each day ends with a breathing reset.
"""
import os

PLAN = """7-Day Desk-Break Plan: 5 min a day, no equipment, at your desk. Moves are gentle; stop any that hurts. Each day ends: breathe in 4, out 6, x4.

Day 1, 10:30am - Neck: chin tucks x8 (hold 3s each), slow neck half-circles x4 each way, shoulder rolls x10 backward.
Day 2, 2:30pm - Eyes: gaze 20 ft away 20s, blink slowly x10, palm your eyes 30s, near-far focus x6.
Day 3, 10:30am - Chest: hands clasped behind back, lift gently 15s x2; arm cross-body stretch 15s each side; shoulder-blade squeezes x10.
Day 4, 2:30pm - Back: sit tall, arch and round your spine x8; seated twist 15s each side; stand and reach up 10s.
Day 5, 10:30am - Hands: wrist circles x10 each way, finger spreads x10, prayer stretch 15s, shake hands loose 20s.
Day 6, 2:30pm - Legs: march in place 30s, calf raises x12, seated knee lifts x8 each leg, ankle circles x10 each way.
Day 7, 4pm - Full reset: chin tucks x5, shoulder rolls x5, eye rest 20s, seated twist 15s each side, stretch tall 10s, breathe in 4, out 6, x6."""

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAN)
    print(f"Wrote {len(PLAN)} characters to {path}")

if __name__ == "__main__":
    main()
