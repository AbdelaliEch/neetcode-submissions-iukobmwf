class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        output = []
        for i, num in enumerate(nums):
            while q and num > q[-1][1]:
                q.pop()
            q.append((i, num))



            if i - q[0][0] >= k:
                q.popleft()



            if i >= k - 1:
                output.append(q[0][1])


        return output


            