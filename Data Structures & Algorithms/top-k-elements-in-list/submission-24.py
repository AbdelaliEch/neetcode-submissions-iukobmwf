class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        buckets = [[] for _ in range(len(nums))]

        # print(count)
        for num in count:
            buckets[count[num] - 1].append(num)

        # print(buckets)
        res = []
        for i in range(len(buckets) - 1, -1, -1):
            # print(i)
            for n in buckets[i]:
                if k == 0:
                    return res
                res.append(n)
                k -= 1
        return res