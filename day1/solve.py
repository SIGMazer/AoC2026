from collections import Counter

def read_input(file_name: str) -> list[str]:
    with open(file_name, 'r') as file:
        return [line.strip() for line in file.readlines()]



def solve1(lines: list[str]) -> int:
    counter = Counter(line for line in lines)
    return int(counter.most_common(3)[0][0]) * int(counter.most_common(3)[1][0]) * int(counter.most_common(3)[2][0])

def solve2(lines: list[str]) -> int:
    counter = Counter(line for line in lines)
    least_common = counter.most_common()[:-4:-1]
    return int(least_common[0][0]) * int(least_common[1][0]) * int(least_common[2][0])
lines = read_input('input')
print(solve1(lines))
print(solve2(lines))