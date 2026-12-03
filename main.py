"""Forward the wallet-mood emoji entry to the scorer.

The oew bounty wants exactly one emoji and nothing else. This file
recounts the staged symbol, refuses anything extra, and places the
survivor into the output directory.
"""
import json
import os
import pathlib
import unicodedata

TAG = "u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9"
ONE = 1


def pull_symbol():
    home = pathlib.Path(__file__).resolve().parent
    blob = (home / "entry.txt").read_text(encoding="utf-8")
    return blob.strip()


def weigh(symbol):
    flags = []
    units = len(symbol)
    if units != ONE:
        flags.append(f"got {units} characters, need exactly {ONE}")
    if units == 1 and unicodedata.category(symbol) == "Zs":
        flags.append("plain space is not an emoji")
    return flags, units


def place(symbol):
    yard = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    yard.mkdir(parents=True, exist_ok=True)
    stone = yard / "entry.txt"
    stone.write_text(symbol + "\n", encoding="utf-8")
    return stone


def flow():
    symbol = pull_symbol()
    flags, units = weigh(symbol)
    book = {
        "bounty": TAG,
        "symbol": symbol,
        "codepoint": f"U+{ord(symbol):04X}" if units == 1 else "n/a",
        "chars": units,
        "requirement": ONE,
        "flags": flags,
        "placed": False,
    }
    if not flags:
        book["at"] = str(place(symbol))
        book["placed"] = True
    print(json.dumps(book))
    return 1 if flags else 0


raise SystemExit(flow())
