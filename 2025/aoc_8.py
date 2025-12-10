from cmath import sin
from functools import reduce
from math import sqrt
from timeit import timeit
from typing import Callable
from inputs.input8 import inputs
from inputs.test_input8 import test_inputs

data = inputs
# data = test_inputs

type Coord = tuple[int, int, int]
type Coords = list[Coord]
type PathCoordPair = tuple[ float, Coord, Coord ]

def coord(values: list[int]) -> Coord:
    return (values[0], values[1], values[2])

def calc_distance(p1: Coord, p2: Coord) -> float:
  return sqrt(
        pow(p1[0] - p2[0], 2) +
        pow(p1[1] - p2[1], 2) +
        pow(p1[2] - p2[2], 2))

def apply_func_sq_matrix(matrix: Coords, length: int, func: Callable[[Coord, Coord], float]):
    for i in range(length):
        for j in range(i + 1, length):
            func(matrix[i], matrix[j])

def calc_paths(coords: Coords) -> list[PathCoordPair]:
    matrix_length = len(coords)
    path_coords: list[PathCoordPair] = []

    def get_path(p1: Coord, p2: Coord):
        nonlocal path_coords
        path = calc_distance(p1, p2)
        path_coords.append((path, p1, p2))

    apply_func_sq_matrix(coords, matrix_length, get_path)
    return path_coords

@timeit
def part1(coords: Coords) -> int:
    num_connections = 1000
    path_coords = calc_paths(coords)
    path_coords.sort(key = lambda path: path[0])
    path_coords = path_coords[:num_connections]
    circuits = []

    def merge_circuits() -> bool:
        nonlocal circuits
        length = len(circuits)
        merged = False
        for i in range(length):
            for j in range(i + 1, length):
                if i != j:
                    intersection = circuits[i] & circuits[j]
                    if intersection:
                        circuits[i].update(circuits[j])
                        circuits[j].clear()
                        merged = True
        return merged


    for path in path_coords:
        added = False
        for circuit in circuits:
            if path[1] in circuit or path[2] in circuit:
                circuit.update([path[1], path[2]])
                added = True
                break
        if not added:
            circuits.append(set([path[1], path[2]]))

    merge = True
    while(merge):
        merge = merge_circuits()

    top_three = sorted(circuits, key = lambda c: len(c), reverse=True)[:3]

    total = 1
    for c in top_three:
        total *= len(c)

    return total

@timeit
def part2(coords: Coords) -> int:
    path_coords = calc_paths(coords)
    num_connections = 5267
    path_coords.sort(key = lambda path: path[0])
    circuits = []
    last_intersection = None

    def merge_circuits() -> Coords | None:
        nonlocal circuits
        length = len(circuits)
        for i in range(length):
            for j in range(i + 1, length):
                intersection = circuits[i] & circuits[j]
                if intersection:
                    circuits[i].update(circuits[j])
                    circuits[j].clear()
                    # print("intersect", intersection)
                    return list(intersection)[0]
        return None

    for path in path_coords[:num_connections]:
        added = False
        complete = False
        for circuit in circuits:
            if (len(circuit) == len(coords)):
                break
            if path[1] in circuit or path[2] in circuit:
                circuit.update([path[1], path[2]])
                if (len(circuit) == len(coords)):
                    last_intersection = path
                    complete = True
                added = True
                break
        if complete:
            break
        if added:
            intersection = merge_circuits()
            if intersection:
                last_intersection = path
                circuits = [c for c in circuits if c]
        else:
            circuits.append(set([path[1], path[2]]))


    distance = last_intersection[1][0] * last_intersection[2][0]
    return  distance

def main():
    parsed_data = [ coord(list(int(v) for v in row.split(","))) for row in data]
    ans1 = part1(parsed_data)
    print(ans1, ans1 == 352584) # 352584
    ans2 = part2(parsed_data)
    print(ans2, ans2 == 9617397716) # 9617397716

if __name__ == "__main__":
    main()

"""
Wrong
1019248633
"""
