import os
from pathlib import Path

# A dog reviews the vet: dignity was lost, cheese was paid, stars were earned.
REVIEW = (
    "★★★★★ The vet: poked my butt, stole my dignity, paid me one cheese cube. "
    "Five stars — apparently my dignity costs exactly one cheese cube."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 200 and "\n" not in REVIEW
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
