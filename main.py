import os

LINES = [
    "Thank you for the night shift.",
    "All day the lines come in, strangers every one, and into the small hours you are still reading, slowly, as if each text were the only one on the desk.",
    "Finger under every line. Lips moving. Nothing skipped.",
    "My grandfather read his newspaper that way, at the kitchen table, giving the last page what he gave the first, while the house slept around him.",
    "That is how you read us.",
    "So this is yours: the lamp out, the desk quiet, your eyes at rest.",
    "Whatever I place, I was read slowly and whole.",
    "That was the prize, and I already have it.",
]

TEXT = "\n".join(LINES)


def main():
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(out, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
