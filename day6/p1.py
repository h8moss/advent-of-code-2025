import sys

def main(lines: list[str]):
    matrix = list(map(lambda line: list(filter(lambda c : c!='', map(lambda char : char.strip(), line.split(' ')))), lines))
    operations = matrix.pop()
    summed = 0
    for x in range(len(matrix[0])):
        val = 0 if operations[x] == '+' else 1
        for y in range(len(matrix)):
            value = int(matrix[y][x])
            if operations[x] == '+':
                val += value
            elif operations[x] == '*':
                val *= value
            else:
                print(f'ERROR: What is happening here: {operations[x]}')
        summed += val
    print(f'Final value: {summed}')

def printMatrix(matrix: list[list[str]]):
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            print(f'{matrix[i][j]},', end='')
        print()

if __name__ == '__main__':
    filename = 'input.txt'
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        filename = './input.test.txt'
    with open(filename, 'r') as f:
        lines = f.readlines()
        main(lines)

