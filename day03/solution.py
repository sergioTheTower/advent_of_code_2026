from pathlib import Path


def partOne(text: str) -> int:
    grid = text.split()
    ROWS = len(grid)
    COLS = len(grid[0])
    result = 0
    for row in range(ROWS):
        for col in range(COLS):
            # Skip over non-trees.
            if grid[row][col] == ".":
                continue
            # Found Top Left tree, now check for another tree on the same row
            for corner in range(col + 1, COLS):
                # Skip over non-trees.
                if grid[row][corner] == ".":
                    continue
                # Found Top Right tree on the same row!
                distance = corner - col
                # Check if the bottom right and bottom left tree exists.
                if (
                    distance + row < ROWS
                    and grid[distance + row][col] == "#"
                    and grid[distance + row][corner] == "#"
                ):
                    result += 1
    return result


def partTwo(text: str) -> int:
    grid = text.split()
    ROWS = len(grid)
    COLS = len(grid[0])
    result = 0

    for size in range(1, min(ROWS, COLS)):
        for top in range(ROWS - size):
            bottom = top + size
            for left in range(COLS - size):
                right = left + size

                for offset in range(size):
                    if (
                        grid[top][left + offset] == "#"  # Top edge
                        and grid[top + offset][right] == "#"  # Right edge
                        and grid[bottom][right - offset] == "#"  # Bottom edge
                        and grid[bottom - offset][left] == "#"  # Left edge
                    ):
                        result += 1

    return result


def main() -> None:
    text = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip("\n")
    print("Part 1: ", partOne(text))
    print("Part 2:", partTwo(text))


if __name__ == "__main__":
    main()
