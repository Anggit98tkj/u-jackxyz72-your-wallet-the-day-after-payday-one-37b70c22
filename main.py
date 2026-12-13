import os
from pathlib import Path

ENTRY = (
    "You didn't spend me, you evicted me: rent 1.2jt, electric token 347k, "
    "300k lent to Dimas 'until Tuesday,' 89k reward sushi. I am now a one "
    "room apartment for a single 500 coin."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
