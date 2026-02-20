def split_ids(line):
    # return list(map(line.split(','), lambda x : x.split('-')))
    return list(map(lambda x: x.split('-'), line.split(',')))

def main(lines):
    ids = split_ids(lines[0])
    summed = 0
    for idVal in ids:
        for i in range(int(idVal[0]), int(idVal[1])+1):
            s = str(i)
            if len(s) < 2:
                continue
            for partialIndex in range(1, len(s)):
                partial = s[:partialIndex]
                ratio = len(s) / len(partial)

                # print(partial, ratio)
                if ratio == len(s) // len(partial):
                    if partial*int(ratio) == s:
                        print(i)
                        summed += i
                        break
            
    print('FINAL: ', summed)

if __name__ == '__main__':
    with open('./input.txt') as f:
        lines = f.readlines()
        main(lines)
