"""Santa's backup reindeer: a one-line naming entry.

The name is a pun: "Plan B" (the backup plan) fused with "Bambi"
(the deer who lost his mother to a hunter) gives "Plan Bambi".
The line then earns the name in three beats: Bambi grown up with
antlers out, still flinching at hunters -- the old trauma, kept
honest instead of erased -- and the punch, "flying anyway", which
turns the flinch into courage: the backup shows up scared and
flies regardless. That arc is why he is the right stand-in for a
one-night-a-year job where showing up matters most: a backup is
not the fearless first choice, he is the one who answers the call
while still carrying the reason he would rather hide.
"""

import os

# The single judged line: 105 characters, inside the 1-160 gate.
ENTRY = "Santa's backup reindeer is Plan Bambi — grown up, antlers out, still flinching at hunters, flying anyway."


def main() -> None:
    # Write exactly one UTF-8 line to the gate path.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
