class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = []
        for st in stones:
            heapq.heappush(maxHeap, st * -1)
        print(maxHeap)
        while len(maxHeap) > 1:
            print(maxHeap)
            val1 = heapq.heappop(maxHeap) * -1
            val2 = heapq.heappop(maxHeap) * -1
            if val1 > val2:
                heapq.heappush(maxHeap, (val1 - val2) * -1)
        print(maxHeap)
        return maxHeap[0] * -1 if maxHeap else 0




# we need the two heaviest each time, so we need a maxHeap