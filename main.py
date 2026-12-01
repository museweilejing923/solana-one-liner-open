"""Solana one-liner: the internet's express lane, pitched plainly."""
import os, sys
ENTRY = "Solana is the internet's express lane: send money, art, or game items worldwide in seconds for less than a cent, no bank required."
MAX_LEN = 200
MIN_WORDS = 15
PITCH_WORDS = ("seconds", "express lane")
def bail(problem):
    print(f"rejected: {problem}", file=sys.stderr)
    raise SystemExit(1)
def ensure_present(line):
    if not line.strip(): bail("line is empty")
    if len(line) > MAX_LEN: bail("line is longer than 200 characters")
def ensure_clean(line):
    if "\n" in line or "\r" in line: bail("line must stay on one line")
    if any(ord(ch) < 32 for ch in line): bail("line holds a control character")
def ensure_solana(line):
    if not line.startswith("Solana"): bail("line must open with Solana")
    for word in PITCH_WORDS:
        if word not in line: bail(f"line must keep the phrase {word}")
def ensure_newcomer(line):
    if "no bank" not in line: bail("line must speak to newcomers")
    if "less than a cent" not in line: bail("line must name the tiny cost")
def ensure_shape(line):
    if len(line.split()) < MIN_WORDS: bail("line is too thin to land")
    if not line.endswith("."): bail("line must end with a period")
def check_entry(line):
    ensure_present(line); ensure_clean(line)
    ensure_solana(line); ensure_newcomer(line); ensure_shape(line)
def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")
def main():
    check_entry(ENTRY)
    path = destination()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    with open(path, "rb") as fh:
        if fh.read() != (ENTRY + "\n").encode("utf-8"):
            bail("output does not match entry")
if __name__ == "__main__":
    main()
