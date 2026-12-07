#!/usr/bin/env python3
"""Entry for make.fun bounty: Bitcoin Closing Price on 7 December"""
import os

TEXT = "Bitcoin daily close (Binance BTC/USDT) on 7 December 2026: $48,000. Reason: BTC rebounded 10% from the $43,660 low to $48,500 on $49B volume, holding above the broken $47,300 resistance into the close."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
