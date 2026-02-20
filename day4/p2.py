import sys

def remove_rolls(roll_map: list[list[str]]):
    summed = 0
    newMap = [['.' for _ in range(len(roll_map[y]))] for y in range(len(roll_map))]
    for x in range(len(roll_map)):
        for y in range(len(roll_map[x])):
            if (roll_map[x][y] == '@'):
                atCounter = 0
                for deltaX in [-1,0,1]:
                    for deltaY in [-1,0,1]:
                        newX = x+deltaX
                        newY = y+deltaY
                        if newX < 0 or newX >= len(roll_map) or newY < 0 or newY >= len(roll_map[newX]) or (deltaX == 0 and deltaY == 0):
                            continue
                        if roll_map[newX][newY] == '@':
                            atCounter += 1
                if atCounter < 4:
                    summed += 1
                else:
                    newMap[x][y] = '@'
            else:
                pass
    return (newMap, summed)

def main(lines: list[list[str]]):
    lines = list(map(lambda x: x[:len(x)-1], lines))
    myMap = lines
    summed = 0
    i = 0
    printMap(myMap)
    while True:
        i+= 1
        result = remove_rolls(myMap)
        myMap = result[0]
        summed += result[1]
        print(f'iteration: {i} - summed: {summed}')
        printMap(myMap)
        if result[1] == 0:
            break
    print(summed)

def printMap(mapped: list[list[str]]):
    for x in range(len(mapped)):
        for y in range(len(mapped[x])):
            print(mapped[x][y], end='')
        print()

if __name__ == '__main__':
    filename = 'input.txt'
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        filename = './test_input.txt'
    with open(filename, 'r') as f:
        lines = f.readlines()
        lines = list(map(lambda line : list(line), lines))
        main(lines)
