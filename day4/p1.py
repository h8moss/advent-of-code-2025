import sys

def main(lines):
    summed = 0
    for x in range(len(lines)):
        for y in range(len(lines[x])):
            if (lines[x][y] == '@'):
                atCounter = 0
                for deltaX in [-1,0,1]:
                    for deltaY in [-1,0,1]:
                        newX = x+deltaX
                        newY = y+deltaY
                        if newX < 0 or newX >= len(lines) or newY < 0 or newY > len(lines[newX]) or (deltaX == 0 and deltaY == 0):
                            continue
                        if lines[newX][newY] == '@':
                            atCounter += 1
                # print(atCounter, end='')
                if atCounter < 4:
                    summed += 1
            else:
                pass
                # print('.', end='')
        # print('')
    print(summed)


if __name__ == '__main__':
    filename = 'input.txt'
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        filename = './test_input.txt'
    with open(filename, 'r') as f:
        lines = f.readlines()
        main(lines)
