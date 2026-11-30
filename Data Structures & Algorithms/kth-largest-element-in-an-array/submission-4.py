class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        minHeap = []

        for num in nums:
            if len(minHeap) < k:
                heapq.heappush(minHeap, num)
            elif num > minHeap[0]:
                heapq.heappop(minHeap)
                heapq.heappush(minHeap, num)
        # print(minHeap)
        return minHeap[0]
                


# the kth largest, means that kth must be at the start of the heap
# so every element in the heap will be bigger than him, so min heap
# min heap to store the min of the maxes