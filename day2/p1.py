def split_ids(line):
    # return list(map(line.split(','), lambda x : x.split('-')))
    return list(map(lambda x: x.split('-'), line.split(',')))

def main(lines):
    ids = split_ids(lines[0])
    summed = 0
    for idVal in ids:
        for i in range(int(idVal[0]), int(idVal[1])+1):
            s = str(i)
            if len(s) % 2 == 0:
                halfLen = len(s) // 2
                if s[:halfLen] == s[halfLen:]:
                    print(i)
                    summed += i
    print('FINAL: ', summed)

if __name__ == '__main__':
    with open('./input.txt') as f:
        lines = f.readlines()
        main(lines)
