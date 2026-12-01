from collections import defaultdict
from pathlib import Path
from re import split


def part1(text: str) -> int | str:
    # Convert string to list, get freq count for IDs.
    ids = split("\n", text)
    freq = defaultdict(int)
    for id in ids:
        freq[id] += 1
    # Use buckets to store count as the index and save the ID to the array
    buckets = [[] for _ in range(len(ids) + 1)]
    for id, count in freq.items():
        buckets[count].append(id)
    # Use top K to determine the top freq IDs.
    k = 3
    top_values = []
    for ids in reversed(buckets):
        if len(ids) == 0:
            continue
        for id in ids:
            if k == 0:
                break
            top_values.append(id)
            k -= 1
    # multiply the top values together.
    result = 1
    for id in top_values:
        result *= int(id)
    return result


def part2(text: str) -> int | str:
    # Convert string to list, get freq count for IDs.
    ids = split("\n", text)
    freq = defaultdict(int)
    for id in ids:
        if id == "":
            continue
        freq[id] += 1
    # Use buckets to store count as the index and save the ID to the array
    buckets = [[] for _ in range(len(ids) + 1)]
    for id, count in freq.items():
        buckets[count].append(id)
    # Use top K to determine the top freq IDs.
    k = 3
    bottom_values = []
    for ids in buckets:
        if len(ids) == 0:
            continue
        for id in ids:
            if k == 0:
                break
            bottom_values.append(id)
            k -= 1
    # multiply the top values together.
    result = 1
    for id in bottom_values:
        result *= int(id)
    return result


def main() -> None:
    text = Path(__file__).with_name("input.txt").read_text(encoding="utf-8")
    print("Part 1:", part1(text))
    print("Part 2:", part2(text))


if __name__ == "__main__":
    main()
