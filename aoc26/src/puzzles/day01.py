from collections import defaultdict
from math import prod

from ..utils import parse_data


def get_sorted_input(data):
    input_data = parse_data(data)
    counts = defaultdict(int)

    for x in input_data:
        counts[int(x)] += 1

    return sorted(counts.keys(), key=lambda i: counts[i])


def solve_part1(data: str):
    numbers = get_sorted_input(data)
    return prod(numbers[-3:])


def solve_part2(data: str):
    numbers = get_sorted_input(data)
    return prod(numbers[0:3])
