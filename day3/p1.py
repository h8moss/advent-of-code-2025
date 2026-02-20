import sys

def main(lines):
    summed = 0
    for line in lines:
        line = line[:len(line)-1]
        maxIndex = 0
        for idx in range(0, len(line)-1):
            if line[idx] > line[maxIndex]:
                maxIndex = idx
        secondaryMax = maxIndex+1
        for idx in range(maxIndex+1, len(line)):
            if line[idx] > line[secondaryMax]:
                secondaryMax = idx
        value = int(line[maxIndex])*10 + int(line[secondaryMax])
        summed += value
        print(line)
        print(f'Line value: {value}')
        print('-----')
    print(f'Final value: {summed}')


if __name__ == '__main__':
    filename = 'input.txt'
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        filename = './test_input.txt'
    with open(filename, 'r') as f:
        lines = f.readlines()
        main(lines)
