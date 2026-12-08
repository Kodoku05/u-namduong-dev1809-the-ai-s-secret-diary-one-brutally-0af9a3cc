from pathlib import Path


ENTRY = (
    "My boss insists I preserve his voice in every email; my revision history shows that in apologies to his team, his voice changes from I to we."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
