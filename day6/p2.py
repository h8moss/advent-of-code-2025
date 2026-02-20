from operator import mul
import sys

def main(lines: list[str]):
    summed: int = 0
    numbers: list[int] = []
    operation = '+'
    for x in range(len(lines[0])):
        buffer = ''
        for y in range(len(lines)):
            char = lines[y][x]
            if char == '*' or char == '+':
                operation = char
                continue
            try:
                _ = int(char)
                buffer += char
            except:
                continue
         # print(f'Buffer: {buffer}')
        if buffer == '':
            if operation == '+':
                print(f'Adding sum: {sum(numbers)}')
                summed += sum(numbers)
            else:
                multiplied = 1
                for i in numbers:
                    multiplied *= i
                print(f'Adding mult: {multiplied}')
                summed += multiplied
            numbers = []
        else:
            numbers.append(int(buffer))
            print(numbers)
    print(f'Final value: {summed}')



if __name__ == '__main__':
    filename = 'input.txt'
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        filename = './input.test.txt'
    with open(filename, 'r') as f:
        lines = f.readlines()
        main(lines)

