import os

LINE = "Hailston forecast: egg-sized hail expected, 47 hits. Assessor Griggs logged it as mineral income, billed the sky."

# Gate guard: the bounty gate requires /output/entry.txt to be UTF-8,
# 1-120 chars, not only whitespace, with no trailing newline. Fail loudly
# at import time if the line ever drifts out of gate, instead of shipping
# a silently invalid entry.
assert 1 <= len(LINE) <= 120, f"entry is {len(LINE)} chars, gate is 1-120"
assert LINE.strip(), "entry must not be only whitespace"
assert LINE == LINE.strip(), "entry must not start/end with whitespace"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
