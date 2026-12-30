"""Print the one-sentence excuse the bus itself would make."""


def excuse() -> str:
    return (
        "I did see you waving, but you were standing in the noodle-shop "
        "steam and my mirror misted over, and by the time it cleared I "
        "was already braking for the man who had pulled the cord while "
        "holding a bowl of soup with both hands."
    )


if __name__ == "__main__":
    text = excuse()
    print(text)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass
