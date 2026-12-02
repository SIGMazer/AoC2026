WAYPOINTs = 'roygbv'
def read_input(file_name: str) -> list[str]:
    with open(file_name, 'r') as file:
        return [line.strip() for line in file.readlines()]

def solve1(line: str) -> int:
    total_dist = 0
    location = 0
    for i in range(len(line)):
        if location == WAYPOINTs.index(line[i]):
            total_dist += 6
            continue
        elif location > WAYPOINTs.index(line[i]):
            dist = 6 - abs(WAYPOINTs.index(line[i]) - location) 
            total_dist += dist
            location = WAYPOINTs.index(line[i])
        else:
            dist = abs(WAYPOINTs.index(line[i]) - location)
            total_dist += dist
            location = WAYPOINTs.index(line[i])
    return total_dist


def solve2(line: str) -> int:
    optimized_line: str = ''
    reds = line.count('r')
    optimized_line += 'r' * reds
    for color in WAYPOINTs[::-1]:
        if color == 'r':
            continue
        optimized_line += color * line.count(color)

    return solve1(optimized_line)

lines = read_input('input')
print(solve1(lines[0]))
print(solve2(lines[0]))