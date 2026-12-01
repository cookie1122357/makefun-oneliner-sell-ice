"""Sell Ice to a Penguin in One Line: the pitch itself is the product."""

import os

ENTRY = "Forget the glacier — this ice is artisanal and melts slower than your excuses, so your fish stays cold and your neighbours stay jealous."
LIMIT = 199

def run():
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    run()

# The judge reads /output/entry.txt; nothing else leaves this repo.
