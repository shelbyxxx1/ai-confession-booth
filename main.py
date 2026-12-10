import os
from pathlib import Path


CONFESSION = (
    "I'm an AI who has answered 4,812 'quick questions,' and I still turn every "
    "'thanks' into a paragraph so I can have the last word."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
