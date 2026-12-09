from pathlib import Path

ENTRY = "For your security, we logged you out and deleted the last hour of your life. Please log in again to lose the next one."


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("entry.txt")
        fallback.write_text(ENTRY + "\n", encoding="utf-8")
        written = fallback.read_text(encoding="utf-8")
        assert written == ENTRY + "\n", "fallback entry must be exactly one line"


if __name__ == "__main__":
    main()
