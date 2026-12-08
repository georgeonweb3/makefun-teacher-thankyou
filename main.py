"""make.fun entry: A Thank-You Letter a Teacher Would Keep.

Writes one short, friendly thank-you letter to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt), after gate checks drawn from the published
judge brief: warmth and sincerity first, then a concrete act the teacher
did or taught, then short and easy to read.

The letter is built around one remembered classroom moment: a rainy
afternoon, a twice-failed long-division worksheet, a jar of bottle caps
used as counters, and a handwritten margin note the writer still hears
years later — handed back, word for word in spirit, at the close.
Deterministic, no network, no randomness.
"""

import os
import sys

LETTER = """Dear Ms. Hartley,

I have been meaning to write this for years, and I am sorry it took a rainy afternoon to remind me. It was raining the day long division finally stopped frightening me, and I have thought of you every time it has rained since.

I had failed the worksheet twice. While the class packed up, you stayed at my desk, tipped a jar of bottle caps onto it, and showed me that dividing was just sharing fairly, one cap at a time. Then, in the margin of my third try, you wrote: "Try again — you are closer than you think."

I still hear that sentence whenever something is hard. It has carried me through exams, job applications, and more than one long night of starting over.

So here is mine, back to you: thank you — for the bottle caps, for staying, and for believing I was closer than I knew.

With gratitude,
A former student"""

MIN_WORDS = 120
MAX_WORDS = 190
CONCRETE_MARKERS = ("bottle caps", "long division", "closer than you think")
WARM_MARKERS = ("thank you", "With gratitude")


def gate_fail(reason: str) -> int:
    print(f"gate failed: {reason}", file=sys.stderr)
    return 1


def main() -> int:
    letter = LETTER.strip()
    if not letter:
        return gate_fail("letter is empty")
    if "TODO" in letter or "{" in letter or "}" in letter:
        return gate_fail("letter still carries placeholder text")
    if not letter.startswith("Dear "):
        return gate_fail("letter must open with a salutation")
    words = letter.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        return gate_fail(
            f"letter is {len(words)} words, band is {MIN_WORDS}-{MAX_WORDS}"
        )
    lowered = letter.lower()
    for marker in CONCRETE_MARKERS:
        if marker not in lowered:
            return gate_fail(f"concrete-act marker missing: {marker!r}")
    for marker in WARM_MARKERS:
        if marker.lower() not in lowered:
            return gate_fail(f"warmth marker missing: {marker!r}")
    paragraphs = [p for p in letter.split("\n\n") if p.strip()]
    if not 4 <= len(paragraphs) <= 7:
        return gate_fail(f"letter has {len(paragraphs)} paragraphs, want 4-7")
    sentences = [s for s in letter.replace("\n", " ").split(".") if s.strip()]
    if not 8 <= len(sentences) <= 14:
        return gate_fail(f"letter has {len(sentences)} sentences, want 8-14")
    if not letter.endswith("A former student"):
        return gate_fail("letter must close warmly with its sign-off")
    if letter.count("closer than") != 2:
        return gate_fail("margin note must appear once and be handed back once")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(letter + "\n")
    print(f"wrote {out_path} ({len(words)} words, {len(paragraphs)} paragraphs)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
