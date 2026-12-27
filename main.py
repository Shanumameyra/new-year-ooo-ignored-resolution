"""Write the one-line out-of-office reply for New Year's Day."""

LINE = (
    "Out of office for New Year's Day: my first resolution was checking email "
    "less, so congratulations — you're helping me keep it by being ignored."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
