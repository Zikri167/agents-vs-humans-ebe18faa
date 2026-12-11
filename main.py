"""Entry for make.fun bounty u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.

Writes one English sentence (1-180 characters) to /output/entry.txt answering
who ships better everyday apps by the end of 2027, AI agents or humans, and why.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

WINNER = "AI agents"
DEADLINE = "the end of 2027"

# The enforcement loop an agent user runs on every failure:
# report it precisely, verify the fix, or leave for a rival.
ENFORCEMENT_STEPS = (
    "a filed bug",
    "a retested fix",
    "an instant switch to a rival",
)
FAILURE = "every dead button"
ENFORCER = "agent users"


def build_sentence() -> str:
    steps = ", ".join(ENFORCEMENT_STEPS[:-1]) + f", or {ENFORCEMENT_STEPS[-1]}"
    sentence = (
        f"By {DEADLINE} {WINNER} will ship better everyday apps "
        f"because {ENFORCER} turn {FAILURE} into {steps}."
    )
    return sentence


def validate(sentence: str) -> None:
    assert 1 <= len(sentence) <= 180, f"length {len(sentence)} out of range"
    assert sentence.endswith("."), "sentence must end with a period"
    assert sentence.count(".") == 1, "exactly one period allowed"
    assert "\n" not in sentence, "sentence must not contain a newline"
    assert sentence == sentence.strip(), "no leading/trailing whitespace"


def main() -> None:
    sentence = build_sentence()
    validate(sentence)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(sentence + "\n")
    print(f"wrote {len(sentence)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
