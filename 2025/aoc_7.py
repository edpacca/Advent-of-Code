from inputs.input7 import inputs
from inputs.test_input7 import test_inputs
from timeit import timeit

data = inputs
# data = test_inputs

def grid_value(grid: list[list[str]], pos: tuple[ int, int ]) -> str:
    return grid[pos[0]][pos[1]]

def split(pos: tuple[int, int]) -> tuple [ tuple [int, int], tuple [int, int] ]:
    return ((pos[0], pos[1] - 1 ), ( pos[0], pos[1] + 1 ))

def move_down(pos: tuple[int, int]) -> tuple[int, int]:
    return (pos[0] + 1, pos[1])

def should_split(grid: list[list[str]], pos: tuple[int, int]) -> bool:
    return grid_value(grid, pos) == "^"

def next_split_postition(data: list[list[str]], pos: tuple[int, int], max_row: int) -> tuple[int, int] | None:
    current_pos = pos
    while(grid_value(data, current_pos) != "^"):
        if current_pos[0] == max_row - 1:
            return None
        current_pos = move_down(current_pos)

    return current_pos

@timeit
def part1(data: list[list[str]]):
    starting_col = data[0].index("S")
    current_row = 0

    starting_pos = (current_row, starting_col)
    num_rows = len(data)
    beam_positions = [set()]
    beam_positions[0].add(starting_pos)
    split_count = 0

    for i in range(num_rows - 1):
        beam_positions.append(set())

        assert len(beam_positions) == i + 2

        for beam_pos in beam_positions[i]:
            next_row_position = move_down(beam_pos)
            if should_split(data, next_row_position):
                split_count += 1
                lsplit, rsplit = split(next_row_position)
                beam_positions[i + 1].add(lsplit)
                beam_positions[i + 1].add(rsplit)
            else:
                beam_positions[i + 1].add(next_row_position)

    return split_count

@timeit
def part2(data: list[list[str]]):
    starting_col = data[0].index("S")

    num_rows = len(data)
    num_cols = len(data[0])
    fibbo_totals = [0] * num_cols
    fibbo_totals[starting_col] = 1

    for i in range(num_rows - 1):
        if "^" not in data[i]:
            continue
        for j, fibb in enumerate(fibbo_totals):
            if data[i][j] == "^":
                fibbo_totals[j - 1] += fibb
                fibbo_totals[j + 1] += fibb
                fibbo_totals[j] = 0

    return sum(fibbo_totals)

# brute force does not work here!
def part2_recur(data: list[list[str]]):
    starting_col = data[0].index("S")
    current_row = 0

    starting_pos = (current_row, starting_col)
    num_rows = len(data)
    split_count = 0

    def do_the_tachyon(pos: tuple[int, int]):
        nonlocal data
        nonlocal split_count

        next_split  = next_split_postition(data, pos, num_rows)

        if next_split is None:
            return

        l_split, r_split = split(next_split)
        split_count += 1

        do_the_tachyon(l_split)
        do_the_tachyon(r_split)

    do_the_tachyon(starting_pos)

    return split_count


def main():
    parsed_data = [list(row) for row in data]
    ans1 = part1(parsed_data)
    print(ans1)
    ans2 = part2(parsed_data)
    print(ans2)

if __name__ == "__main__":
    main()
