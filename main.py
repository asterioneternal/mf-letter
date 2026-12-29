#!/usr/bin/env python3
"""Midnight Postmortem - first-customer letter, make.fun bounty entry."""
import os
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "letter.txt"), encoding="utf-8", newline="") as f:
    text = f.read()
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(text)
