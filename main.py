"""Cold brew concentrate recipe entry for make.fun."""

import os

ENTRY = "100g coarse coffee (like sea salt) + 800g cold filtered water (1:8); steep 16h at room temp, paper-strain, never squeeze grounds—that's the bitterness; dilute 1:1 over ice."


def validate(text, limit=180):
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= limit, f"entry must be 1-{limit} characters"
    # Recipe completeness: grams, grind cue, steep time, dilution, anti-bitterness secret.
    for needle in ("100g", "800g", "coarse", "16h", "1:1", "never squeeze"):
        assert needle in text, f"recipe missing {needle!r}"
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
