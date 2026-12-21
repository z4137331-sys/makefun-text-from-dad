"""A text from Dad, written to the entry file."""
from pathlib import Path

TEXT = "HELLO SON. I AM TEXTING NOW. THE CAT IS ON THE ROOF AGAIN. BRING THE LADDER SUNDAY. ALSO I LOVE YOU. DO NOT TELL YOUR MOTHER. LOVE, DAD"


def emit() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit()
