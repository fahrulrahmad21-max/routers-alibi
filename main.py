"""The Router's Alibi — one funny line from a WiFi router, written to /output/entry.txt."""

LINE = "I didn't drop you \u2014 your smart fridge challenged me to a bandwidth duel at 2 a.m., and frankly, it fights dirty."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
