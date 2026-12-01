import aoc_utils.myconfig as utils
import pandas as pd

def part1(input_data):
    return pd.Series(input_data.splitlines()).value_counts().index[:3].to_series().astype(int).prod()

def part2(input_data):
    return pd.Series(input_data.splitlines()).value_counts()[::-1].index[:3].to_series().astype(int).prod()

if __name__ == '__main__':
    input_data = utils.get_data(2026, 1)
    print(f'Part 1: {part1(input_data)}')
    print(f'Part 2: {part2(input_data)}')
