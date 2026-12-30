import os

LINE = (
    "Mrs Doyle rang my bell three times at 8:04 and whispered "
    "'keep going, that's my landlord Mr Hart,' so I passed your "
    "second wave with my doors shut."
)


def main():
    assert 105 <= len(LINE.encode("utf-8")) <= 175
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
