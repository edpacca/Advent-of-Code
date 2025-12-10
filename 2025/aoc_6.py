from inputs.input6 import inputs
from inputs.test_input6 import test_inputs
from functools import reduce

from timeit import timeit

data = inputs
# data = test_inputs

def parse_lines_part1(data: list[str]) -> list[list[str]]:
    return [[v for v in row.strip().split(" ") if v != ""] for row in data]


def parse_lines_part2(data: list[str]) -> tuple[ list[list[int]], list[str] ]:
    values = [list(row) for row in data[:-1]]
    ops = [op for op in data[-1].split(" ") if op != ""]
    max_len = max([len(line) for line in values])
    for line in values:
        for i in range(max_len - len(line)):
            line.append('')

    cols: list[list[int]] = [[]]

    current_col_index = 0

    for col in range(max_len):
        col_vals = [row[col] for row in values]
        value = "".join(col_vals).strip()

        if value == "":
            current_col_index += 1
            cols.append([])
            continue

        cols[current_col_index].append(int(value))

    return (cols, ops)


def calc(values: list[int], op: str) -> int:
    if op == "+":
        return sum(values)
    elif op == "*":
        return reduce(lambda a, b: a * b, values, 1)

    assert op == "*" or op == "+"

def calc_col(data: list[list[str]], col_index: int) -> int:
    values = [int(row[col_index]) for row in data[:-1]]
    op = data[-1][col_index]
    return calc(values, op)

def calc_col_part2(data: list[list[str]], col_index: int) -> int:
    values = [int(row[col_index]) for row in data[:-1]]
    op = data[-1][col_index]
    return calc(values, op)

@timeit
def part1(data: list[str]) -> int:
    parsed_data = parse_lines_part1(data)
    total = 0
    for i in range(len(parsed_data[0])):
        total += calc_col(parsed_data, i)
    return total

@timeit
def part2(data: list[str]):
    cols, ops = parse_lines_part2(data)
    total = 0
    for i, col in enumerate(cols):
        total += calc(col, ops[i])

    return total

def main():
    # ans1 = part1(data)
    # print(ans1)
    ans2 = part2(data)
    print(ans2)

if __name__ == "__main__":
    main()
