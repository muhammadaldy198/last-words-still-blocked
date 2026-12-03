from pathlib import Path

LINE = "You spent my last percent at 3 a.m. checking your ex's profile for the ninth time — I'm dying, and you're still blocked."


# One vivid incident, escalating to the punchline in the final word.
def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
