from pathlib import Path


def partOne(text: str) -> int:

    total = 0
    barcodes = text.split("\n")
    for barcode in barcodes:
        print(len(barcode))
        for button_count in range(1, len(barcode) + 1):
            buttons = ["?"] * len(barcode)
            valid = True
            for idx, color in enumerate(barcode):
                if color == "?":
                    continue
                slot = idx % button_count
                if buttons[slot] == "?":
                    buttons[slot] = color
                elif buttons[slot] != color:
                    valid = False
                    break
            if valid:
                total += button_count
                break
    return total


def partTwo(text: str) -> int:
    return partOne(text.replace("\n", ""))


def main() -> None:
    text = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip("\n")
    print("Part 1: ", partOne(text))
    print("Part 2:", partTwo(text))


if __name__ == "__main__":
    main()
