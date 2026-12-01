class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        maxHeap = [-cnt for cnt in count.values()]
        heapq.heapify(maxHeap)
        
        
        q = deque()

        time = 0
        # k = 0
        while (maxHeap or q):
            # print(maxHeap, q)
            # k+=1
            time += 1
            
            if maxHeap:
                cnt = heapq.heappop(maxHeap) * -1
                if cnt - 1:
                    q.append((cnt - 1, time + n))

            if q and time == q[0][1]:
                heapq.heappush(maxHeap, q.popleft()[0] * -1)
        
        return time


        


# my idea is to count the occurences of each task
# each time we take the task with the highest number of occurences,