class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-st for st in stones]
        heapq.heapify(maxHeap)
        
        while len(maxHeap) > 1:
            val1 = heapq.heappop(maxHeap) * -1
            val2 = heapq.heappop(maxHeap) * -1
            if val1 > val2:
                heapq.heappush(maxHeap, (val1 - val2) * -1)
        return maxHeap[0] * -1 if maxHeap else 0

# time: O(nlogn)
# space: O(n)


# we need the two heaviest each time, so we need a maxHeap