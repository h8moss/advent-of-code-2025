from itertools import count
from logging import getLoggerClass
import sys

class RangeLeaf():
    def __init__(self, start: int, end: int):
        self.prev: 'RangeLeaf | None' = None
        self.next: 'RangeLeaf | None' = None
        self.start: int = start
        self.end: int = end

    def includesInt(self, other: int):
        result = other >= self.start and other <= self.end
        if result:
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
        print(f'{self.start}-{self.end}')
        if self.next:
            self.next.print()
    
    def count(self)->int:
        print(f'{self.start}-{self.end} COUNTS {self.end-self.start+1}')
        return self.end - self.start+1

class SortedLinkedList():
    def __init__(self):
        self.start: RangeLeaf|None = None

    def insert(self, node: RangeLeaf|None, start:int, end:int)->RangeLeaf:
        if node == None:
            return RangeLeaf(start, end)
        position = node.getOtherPosition(start, end)
        if position < 0:
            newNode = RangeLeaf(start, end)
            # a == b  ->   a == c == b
            if node.prev:
                node.prev.next = newNode
            newNode.prev = node.prev
            node.prev = newNode
            newNode.next = node
            return newNode

        elif position > 0:
            newNode = self.insert(node.next, start, end)
            newNode.prev = node
            node.next = newNode

        else:
            node.start = min(node.start, start)
            node.end = max(node.end, end)
            while (node.prev and node.prev.end >= node.start) or (node.next and node.next.start <= node.end):
                if node.prev and node.prev.end >= node.start:
                    # a == b == c
                    node.start = node.prev.start
                    if node.prev.prev:
                        node.prev.prev.next = node
                    node.prev = node.prev.prev
                if node.next and node.next.start <= node.end:
                    node.end = node.next.end
                    if node.next.next:
                        node.next.next.prev = node
                    node.next = node.next.next
        return node

    def includesInt(self, node: RangeLeaf|None, v: int) -> bool:
        if node == None:
            return False
        if node.start >= v:
            return self.includesInt(node.next, v)
        if node.end <= v:
            return self.includesInt(node.prev, v)
        return True

    def getCount(self, node: RangeLeaf|None)->int:
        if node == None:
            return 0
        else:
            return node.count() + self.getCount(node.next)



def main(lines: list[str]):
    ranges = SortedLinkedList()
    for line in lines:
        line = line[:len(line)-1]
        if line == '':
            break
        split = line.split('-')
        start = int(split[0])
        end = int(split[1])
        ranges.start = ranges.insert(ranges.start, start, end)
        # if ranges.start:
        #     print('----')
        #     ranges.start.print()

    # if ranges.start:
    #     ranges.start.print()
    print(ranges.getCount(ranges.start))


if __name__ == '__main__':
    filename = 'input.txt'
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        filename = './input.test.txt'
    with open(filename, 'r') as f:
        lines = f.readlines()
        main(lines)
