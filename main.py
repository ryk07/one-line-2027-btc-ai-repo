import os

LINE = "By December 2027, I expect Bitcoin near $150,000 as AI agents quietly run a tenth of on-chain payments \u2014 plausible, not certain, and wrong if agents stall on wallets."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
