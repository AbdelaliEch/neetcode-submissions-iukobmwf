class MedianFinder:

    def __init__(self):
        self.smallestMaxHeap = []
        self.biggestMinHeap = []

    def addNum(self, num: int) -> None:
        # print("add", num,  self.smallestMaxHeap, self.biggestMinHeap)
        heapq.heappush(self.smallestMaxHeap, num * -1)

        if len(self.smallestMaxHeap) > len(self.biggestMinHeap) + 1:
            val = heapq.heappop(self.smallestMaxHeap) * -1
            heapq.heappush(self.biggestMinHeap, val)

        if self.smallestMaxHeap and self.biggestMinHeap and self.smallestMaxHeap[0] * -1 > self.biggestMinHeap[0]:
            val = heapq.heappop(self.smallestMaxHeap) * -1
            heapq.heappush(self.biggestMinHeap, val)

        if len(self.biggestMinHeap) > len(self.smallestMaxHeap) + 1:
            val = heapq.heappop(self.biggestMinHeap) * -1
            heapq.heappush(self.smallestMaxHeap, val)

    
    def findMedian(self) -> float:
        # print(self.smallestMaxHeap, self.biggestMinHeap)
        if len(self.smallestMaxHeap) > len(self.biggestMinHeap):
            return self.smallestMaxHeap[0] * -1
        elif len(self.smallestMaxHeap) < len(self.biggestMinHeap):
            return self.biggestMinHeap[0]
        else:
            return (self.smallestMaxHeap[0] * -1 + self.biggestMinHeap[0]) / 2


# we will use two heaps, one for small values, and one for big values
# heap gives access only to first element
# we need to get the max of smaller values and the min of bigger values
# so we will use a maxHeap for small values and a min heap for bigger values    
        