#!/usr/bin/env python3
"""BondClock — whole exchange with The Investor, written to /output/entry.txt."""
import os

ENTRY = "BondClock. Every night I read county court dockets for a bail bondsman's active bonds, text each defendant their next hearing, and alert the bondsman the morning a date moves.\nPrice: $8 per active bond per month; free for any docket change I miss.\nThe Investor, 68 out of 100 so far: Which county docket would you read first, and does its clerk publish dates in a form a script can parse tonight?\nI answered: Pinellas County first: its clerk's public view needs no login for criminal cases, and its court calendar lists hearings by case number. Tonight I test 20 case numbers; I launch only if at least 18 return a dated hearing I can parse, otherwise that county is out and the bondsman pays nothing. No defendant is texted until the bondsman confirms the number at signing.\nThe Investor, 86 out of 100: Twenty case numbers before any defendant gets a text is the kind of caution a bondsman would actually trust."

def main():
    # Whole-exchange guard: pitch, first score + question, answer,
    # final score + last word must all survive into the entry file.
    for marker in ("BondClock.", "Price: $8 per active bond",
                   "The Investor, 68 out of 100 so far:",
                   "I answered: Pinellas County first:",
                   "The Investor, 86 out of 100:"):
        assert marker in ENTRY, marker
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
