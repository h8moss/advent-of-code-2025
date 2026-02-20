import sys

def main(lines):
    summed = 0
    for line in lines:
        line = line[:len(line)-1]
        maxes = [0,1,2,3,4,5,6,7,8,9,10,11]
        for maxIndex in range(len(maxes)):
            startIndex = 0 if (maxIndex == 0) else maxes[maxIndex-1]+1
            endIndex = len(line)-(11-maxIndex)
            maxes[maxIndex] = startIndex
            for index in range(startIndex, endIndex):
                if line[index] > line[maxes[maxIndex]]:
                    maxes[maxIndex] = index
        value = 0
        for idx in maxes:
            value *= 10
            value += int(line[idx])
        summed += value
        print(line)
        print(f'Line value: {value}')
        print(f'Indexes: {maxes}')
        print('-----')
    print(f'Final value: {summed}')


if __name__ == '__main__':
    filename = 'input.txt'
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        filename = './test_input.txt'
    with open(filename, 'r') as f:
        lines = f.readlines()
        main(lines)
