class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.minHeap = []
        self.k = k
        for num in nums:
            if len(self.minHeap) < k:
                heapq.heappush(self.minHeap, num)
            elif num > self.minHeap[0]:
                heapq.heappop(self.minHeap)
                heapq.heappush(self.minHeap, num)

# time: O(nlog(k + 1)): k + 1 instead of k because k can be 1
# space: O(k)

    def add(self, val: int) -> int:
        if len(self.minHeap) < self.k:
            heapq.heappush(self.minHeap, val)
        elif val > self.minHeap[0]:
            heapq.heappop(self.minHeap)
            heapq.heappush(self.minHeap, val)
        return self.minHeap[0]
        
# time: O(log(k + 1))




# looking for kth largest
# so looking for the smallest of the large numbers
# so min heap
# add to heap only numbers bigger than him