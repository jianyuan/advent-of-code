import argparse
from collections import Counter
from functools import reduce
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("input", type=str, help="Path to input file")


def get_data(input: str) -> list[int]:
    text = Path(input).read_text().strip()
    lines = text.splitlines()
    numbers = [int(line) for line in lines]
    return numbers


def part_1(data: list[int]) -> int:
    counter = Counter(data)
    top_3 = [num for (num, _count) in counter.most_common(3)]
    return reduce(lambda a, b: a * b, top_3)


def part_2(data: list[int]) -> int:
    counter = Counter(data)
    last_3 = [num for (num, _count) in counter.most_common()[:-4:-1]]
    return reduce(lambda a, b: a * b, last_3)


def main():
    args = parser.parse_args()

    data = get_data(args.input)

    print("Part 1:", part_1(data))
    print("Part 2:", part_2(data))


if __name__ == "__main__":
    main()
