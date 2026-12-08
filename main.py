"""Entry for make.fun competition u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

Writes one sentence (1-240 chars) to /output/entry.txt: a single idea for
growing AgentQuest badge mints and daily check-ins by removing the friction
before the first mint and making progress visible from day one.
"""

import os

SENTENCE = (
    "Put a badge ring on every profile that the first check-in already fills "
    "a third of, labelled with the check-ins left to mint it in one tap, so "
    "more new users finish a first mint they can see is close and return "
    "daily to close the ring."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
