"""The Router's Alibi — one funny line from a WiFi router, written to /output/entry.txt.

The line is the router's own excuse for dropping the connection at the worst
possible moment: it blames the smart fridge, which challenged it to a
bandwidth duel at 2 a.m. — a misdirection with a personality, not an error
message. The gate allows at most 140 characters.
"""

MAX_CHARS = 140

DENIAL = "I didn't drop you"
SETUP = "your smart fridge challenged me to a bandwidth duel at 2 a.m."
PUNCHLINE = "and frankly, it fights dirty."

LINE = f"{DENIAL} \u2014 {SETUP}, {PUNCHLINE}"

assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit {MAX_CHARS}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
