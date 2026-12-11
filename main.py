"""One Sentence to Grow AgentQuest — make.fun entry. Writes exactly one sentence (174 characters, single line, no trailing newline) to /output/entry.txt when run in the make.fun sandbox, or to ./entry.txt when run locally. Deterministic: no network, no randomness, no time, no environment input."""

import os

SENTENCE = ("Let two badge holders pair up as check-in buddies so both earn a " "shared Duo Streak badge only when both check in on the same day, " "and one missed day breaks the pair's streak.")


def main():
    output_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
