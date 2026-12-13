import argparse
from collections import Counter
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("input", type=str, help="Path to input file")


colors = "roygbv"


def get_data(input: str) -> list[str]:
    return list(Path(input).read_text().strip())


def step_distance(pos: int, ch: str) -> int:
    target = colors.index(ch)
    cur = pos % len(colors)
    return (target - cur - 1) % len(colors) + 1


def part_1(data: list[str]) -> int:
    pos = 0
    total_distance = 0

    for ch in data:
        dist = step_distance(pos, ch)
        pos += dist
        total_distance += dist

    return total_distance


def part_2(data: list[str]) -> int:
    counts = Counter(data)

    pos = 0
    total_distance = 0

    for _ in range(len(data)):
        best_ch = max(
            (ch for ch, count in counts.items() if count > 0),
            key=lambda ch: step_distance(pos, ch),
        )
        dist = step_distance(pos, best_ch)
        counts[best_ch] -= 1
        pos += dist
        total_distance += dist

    return total_distance


def main():
    args = parser.parse_args()

    data = get_data(args.input)

    print("Part 1:", part_1(data))
    print("Part 2:", part_2(data))


if __name__ == "__main__":
    main()
