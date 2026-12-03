

def read_input(file_name: str) -> list[str]:
    with open(file_name, 'r') as file:
        return [line.strip() for line in file.readlines()]


def count_squares(trees: list[str], x: int, y: int) -> int:
    width = len(trees[0])
    height = len(trees)
    square_lenths: list[int] = []
    lens= 0
    squares = 0
    for i in range(x+1, width):
        lens+= 1
        if trees[y][i] == '#':
            square_lenths.append(lens)


    for square_lenth in square_lenths:
        # check if hte current location + square_lenth is within the bounds of the trees
        if square_lenth == 0 or x + square_lenth >= width or y + square_lenth >= height:
            continue
        if trees[y][x + square_lenth] == '#' and trees[y + square_lenth][x] == '#' and trees[y + square_lenth][x + square_lenth] == '#':
            squares += 1
    
    return squares 



def count_squares2(trees: list[str], x: int, y: int) -> int:
    height = len(trees)
    width = len(trees[0])
    squares = 0

    if trees[y][x] != '#':
        return 0

    for dx in range(-width, width):
        for dy in range(-height, height):

            if dx == 0 and dy == 0:
                continue

            if dx < 0 or (dx == 0 and dy < 0):
                continue

            points = [
                (x + dx, y + dy),
                (x - dy, y + dx),
                (x + dx - dy, y + dy + dx)
            ]

            valid = True

            for px, py in points:
                if not (0 <= px < width and 0 <= py < height):
                    valid = False
                    break

                if trees[py][px] != '#':
                    valid = False
                    break

            if valid:
                squares += 1

    return squares



def solve1(trees: list[str]) -> int:
    width = len(trees[0])
    height = len(trees)
    x, y = 0, 0
    count = 0
    while y < height:
        if trees[y][x] == '#':
            count += count_squares(trees, x, y)
            trees[y] = trees[y][:x] + 'O' + trees[y][x+1:]
        x += 1
        if x >= width:
            x = 0
            y += 1
    return count


def solve2(trees: list[str]) -> int:
    width = len(trees[0])
    height = len(trees)
    count = 0
    for y in range(height):
        for x in range(width):
            if trees[y][x] == '#':
                count += count_squares2(trees, x, y)
                trees[y] = trees[y][:x] + 'O' + trees[y][x+1:]
    return count

trees1 = read_input('input')
trees2 = read_input('input')
print(solve1(trees1))
print(solve2(trees2))

