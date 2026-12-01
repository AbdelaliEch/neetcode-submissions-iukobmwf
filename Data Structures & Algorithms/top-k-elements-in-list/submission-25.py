class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        buckets = [[] for _ in range(len(nums))]

        for num in count:
            buckets[count[num] - 1].append(num)

        res = []
        for i in range(len(buckets) - 1, -1, -1):
            for n in buckets[i]:
                res.append(n)
                k -= 1
                if k == 0:
                    return res
        return res

# time: O(n)
# space: O(n)