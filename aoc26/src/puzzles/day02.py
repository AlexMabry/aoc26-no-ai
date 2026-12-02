from itertools import chain, pairwise

from ..utils import parse_data


def get_positions(data: str):
    input_data = "r" + parse_data(data)[0]
    return map(lambda x: "oygbvr".index(x) + 1, input_data)


def get_total(positions):
    return sum([((b - a) % 6 or 6) for a, b in pairwise(positions)])


def solve_part1(data: str):
    return get_total(get_positions(data))


def solve_part2(data: str):
    return get_total(sorted(get_positions(data), reverse=True))