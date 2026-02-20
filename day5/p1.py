import sys

class RangeLeaf():
    def __init__(self, start: int, end: int):
        self.left: 'RangeLeaf | None' = None
        self.right: 'RangeLeaf | None' = None
        self.start: int = start
        self.end: int = end


    def includesInt(self, other: int):
        result = other >= self.start and other <= self.end
        if result:
            print(f'Range: {self.start}-{self.end} includes: {other}')
            pass
        return result

    def includesRange(self, start: int, end: int):
        return self.includesInt(start) or self.includesInt(end) or start < self.start and end > self.end

    def getOtherPosition(self, start: int, end: int):
        if self.includesRange(start, end):
            return 0
        if end < self.start:
            return -1
        return 1

    def print(self):
        if self.left != None:
            self.left.print()
        print(f'{self.start}-{self.end}')
        if self.right != None:
            self.right.print()

    

class SortedRanges():
    def __init__(self):
        self.root: RangeLeaf|None = None

    def insert(self, node: RangeLeaf|None, start:int, end:int)->RangeLeaf:
        if node == None:
            return RangeLeaf(start, end)

        position = node.getOtherPosition(start, end)
        if position == -1:
            node.left = self.insert(node.left, start, end)
        elif position == 1:
            node.right = self.insert(node.right, start, end)
        else:
            node.start = min(node.start, start)
            node.end = max(node.end, end)

        return node
    def includesInt(self, node: RangeLeaf|None, v: int) -> bool:
        if node == None:
            print(f'{v} has no home')
            return False
        if node.start >= v:
            return self.includesInt(node.left, v)
        if node.end <= v:
            return self.includesInt(node.right, v)
        print(f'Range: {node.start}-{node.end} includes: {v}')
        return True



def main(lines: list[str]):
    creatingRanges = True
    ranges = SortedRanges()
    items: list[int] = []
    for line in lines:
        line = line[:len(line)-1]
        if line == '':
            creatingRanges = False
            continue
        if creatingRanges:
            split = line.split('-')
            start = int(split[0])
            end = int(split[1])
            ranges.root = ranges.insert(ranges.root, start, end)
        else:
            items.append(int(line))
    count = 0
    for item in items:
        count += 1 if ranges.includesInt(ranges.root, item) else 0

    print(count)
    # if ranges.root != None:
    #     ranges.root.print()

if __name__ == '__main__':
    filename = 'input.txt'
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        filename = './input.test.txt'
    with open(filename, 'r') as f:
        lines = f.readlines()
        main(lines)
