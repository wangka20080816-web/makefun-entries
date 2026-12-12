"""Write a one-line prediction for 2027 about Bitcoin and AI agents."""

from pathlib import Path

ENTRY = (
    "By December 2027, AI agents will routinely make small Bitcoin "
    "payments under $10, but most payments above $100 will still "
    "require human approval."
)


def main() -> None:
    assert len(ENTRY) <= 200, len(ENTRY)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
