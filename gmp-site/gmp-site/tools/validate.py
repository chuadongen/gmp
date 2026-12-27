"""Validate GMP content against the ledger (answer key).

Usage, from the repo root: python3 tools/validate.py
Checks every file in content/ and the text documents in public/documents/:
  1. every $ amount and % appears in design/ledger.md
  2. superseded and announced figures appear only in their allowed assets
  3. no real-world names appear
Exits non-zero on any failure.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "design" / "ledger.md"
BANNED = [
    r"\bCPF\b", r"MediSave", r"Singpass", r"Retirement Sum", r"Retirement Account",
    r"Ordinary Account", r"Special Account", r"Public Trustee", r"\bIRAS\b", r"\bHDB\b",
    r"Singapore", r"SkillsFuture", r"\bPSEA\b", r"Workfare", r"CareShield", r"\bS\$",
]
RESTRICTED = {
    "$7,400": {"H32", "P02"}, "32.5%": {"H32", "P02"}, "23.5%": {"H32", "P02"},
    "15.5%": {"H32", "P02"}, "$1,400": {"H20", "P02"}, "$1,000": {"H21", "P02", "F03"},
    "$228,200": {"H24", "P01"}, "$114,100": {"H24", "P01"}, "$456,400": {"H24", "P01"},
}
MONEY = re.compile(r"\$\d{1,3}(?:,\d{3})*(?:\.\d+)?")
PCT = re.compile(r"\d+(?:\.\d+)?%")


def main():
    ledger = LEDGER.read_text()
    allowed = set(MONEY.findall(ledger)) | set(PCT.findall(ledger))
    files = list((ROOT / "content").rglob("*.md")) + list((ROOT / "public" / "documents").rglob("*.txt"))
    errors = []
    for f in files:
        text = f.read_text()
        aid = f.name.split("_")[0]
        for pat in BANNED:
            for m in re.finditer(pat, text):
                errors.append(f"{f.relative_to(ROOT)}: real-world term '{m.group(0)}'")
        for fig in MONEY.findall(text) + PCT.findall(text):
            if fig not in allowed:
                errors.append(f"{f.relative_to(ROOT)}: figure {fig} not in ledger")
            if fig in RESTRICTED and aid not in RESTRICTED[fig]:
                errors.append(f"{f.relative_to(ROOT)}: {fig} only allowed in {sorted(RESTRICTED[fig])}")
    if errors:
        print("FAILED\n" + "\n".join(errors))
        sys.exit(1)
    print(f"OK: {len(files)} files checked")


if __name__ == "__main__":
    main()
