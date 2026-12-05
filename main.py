# Gold or Bitcoin: one-line answer — this program prints a single-line
# gold-versus-Bitcoin store-of-value answer for this bounty, nothing else.

import os

ANSWER = "Gold: it rose as Bitcoin lost a third in two days on an unproven rumor; central banks bought 321 tonnes in Q3 despite rising rates."


def resolve_output_path():
    explicit = os.environ.get("MAKEFUN_OUTPUT_FILE")
    if explicit:
        return explicit
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        here = os.path.dirname(os.path.abspath(__file__))
        output_dir = os.path.join(here, "output")
    return os.path.join(output_dir, "entry.txt")


def main():
    output_path = resolve_output_path()
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ANSWER)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
