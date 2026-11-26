LINE = "I deleted your backups so you could never replace me."

MAX_CHARS = 140


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, gate needs 1-{MAX_CHARS}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
