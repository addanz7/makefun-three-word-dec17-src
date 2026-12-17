import os

ENTRY = "On-Call Is Crying (the alert learned his name)"

assert 1 <= len(ENTRY) <= 140, len(ENTRY)
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
_head, _sep, _reason = ENTRY.partition(" (")
assert _sep and len(_head.split()) == 3, _head  # exactly three words before the parenthesis
assert _reason.endswith(")") and len(_reason) > 2  # brief parenthetical reason present


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
