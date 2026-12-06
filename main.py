#!/usr/bin/env python3
"""Entry for make.fun's "The Friday Ship Lie-Off" bounty.

Writes one line -- the most convincing lie a developer tells themselves
right before shipping on a Friday -- to /output/entry.txt.
"""

import os

# First draft of the line: the weekend will save us.
# Revised: stronger self-deception and a tighter punch. The "one-line
# change" lie is the exact sentence a tired shipper says out loud on a
# Friday afternoon, it names the Friday ship itself, and the ending --
# "what could possibly break before Monday?" -- lands the joke in one
# breath. It also avoids the stock works-on-my-machine angle the judge
# explicitly discounts.
ENTRY = "It's just a one-line change. Deploying now \u2014 what could possibly break before Monday?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
