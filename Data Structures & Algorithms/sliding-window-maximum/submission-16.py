class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        output = []
        for i, num in enumerate(nums):
            # print("1:", q)
            while q and num > q[-1][1]:
                q.pop()
            q.append((i, num))

            # print("2:", q)


            if i - q[0][0] >= k:
                q.popleft()

            # print("3:", q)


            if i >= k - 1:
                # print("append now")
                output.append(q[0][1])

            # print()

        return output


            