class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxHeap = []

        for point in points:
            distance = point[0]**2 + point[1]**2
            if len(maxHeap) < k:
                heapq.heappush(maxHeap, (distance * -1, point))
            elif distance * -1 > maxHeap[0][0]:
                heapq.heappop(maxHeap)
                heapq.heappush(maxHeap, (distance * -1, point))
        print(maxHeap)

        res = [point for _, point in maxHeap]
        return res

# we want closest points, so points with min distance
# we need maxheap, because in maxheap we can assure that every point is