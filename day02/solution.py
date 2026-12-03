from pathlib import Path


def part1(text: str) -> int:
    key = "roygbv"
    result = 0
    textIdx = 0
    right = 1
    left = 0

    while textIdx < len(text):
        puzzleChar = text[textIdx]
        if puzzleChar == key[right % len(key)]:
            result += right - left
            textIdx += 1  # next text char
            left = right  # move the window left side so we don't go back
            right += 1
            continue
        right += 1
    return result


def part2(text: str) -> str:
    # Walk backward through the waypoint cycle, starting at red.
    color_order = "rvbgyo"
    groups = []

    for color in color_order:
        count = text.count(color)
        groups.append(color * count)

    print(part1("".join(groups)))
    return "".join(groups)

    # This sucks, fuck my life.
    # chars = list(text)
    # maxChar = text[0]

    # def dfs(index):
    #     nonlocal maxChar
    #     if index == len(chars):
    #         newChar = "".join(chars[:])
    #         if part1(newChar) > part1(maxChar):
    #             maxChar = newChar
    #         return
    #     for i in range(index, len(chars)):
    #         dfs(index + 1)
    #         chars[index], chars[i] = chars[i], chars[index]

    # dfs(0)
    # return maxChar


def main() -> None:
    text = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip("\n")
    print("Part 1:", part1(text))
    print("Part 2:", part2(text))


if __name__ == "__main__":
    main()
