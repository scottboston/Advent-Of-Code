import aoc_utils.myconfig as utils
from itertools import cycle, permutations, dropwhile
import numpy as np
import pandas as pd


def part1(program):
    waypoints = [*"roygbv"]
    c = cycle(waypoints)
    robot = next(c)
    moves = 0
    for waypoint in program:
        moves += 1
        robot = next(c)
        while robot != waypoint:
            moves += 1
            robot = next(c)
    return moves


def part2(program):
    maxroute = 'rvbgyo'
    dtype=pd.CategoricalDtype([*maxroute], ordered=True)
    s = pd.Series([*program], dtype=dtype)
    newroute = s.sort_values().str.cat()
    return part1(newroute)

if __name__ == '__main__':
    input_data = utils.get_data(2026, 2).strip()
    5print(f'Part 1: {part1(input_data)}')
    print(f'Part 2: {part2(input_data)}')
