"""One polite rule for the shared office microwave.

The sign is warm first and funny last: a dearest-colleagues
greeting, a kindly cover-and-wipe request, then the reason
nobody wants to carbon-date Tuesday's curry. The program
writes that single rule to /output/entry.txt, identically
on every run.
"""

import os

# Politeness first, archaeology last: that order is the joke.
# No network, no clock, no randomness: the sign never changes.
GREETING = "Dearest colleagues, kindly cover your lunch"
REQUEST = "and wipe any splatter, so nobody has to"
PAYOFF = "carbon-date Tuesday's curry."

RULE = GREETING + " " + REQUEST + " " + PAYOFF


def main():
    if "\n" in RULE:
        raise ValueError("the rule must stay on one line")
    if not 1 <= len(RULE) <= 160:
        raise ValueError("the rule must fit in 160 characters")
    if not RULE.strip():
        raise ValueError("the rule must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE + "\n")


if __name__ == "__main__":
    main()
