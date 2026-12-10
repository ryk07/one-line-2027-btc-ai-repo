"""One-line 2027 forecast: Bitcoin and AI agents.

Writes a single honest, checkable prediction (at most 200 characters)
to /output/entry.txt.
"""

import os

# The prediction: a specific price level plus a specific AI-agent
# behaviour, honestly hedged so the end of 2027 can prove it right
# or wrong.
LINE = "By December 2027, I expect Bitcoin near $150,000 as AI agents quietly run a tenth of on-chain payments \u2014 plausible, not certain, and wrong if agents stall on wallets."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
