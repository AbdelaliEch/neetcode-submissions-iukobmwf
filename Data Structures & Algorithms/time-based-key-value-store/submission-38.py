class TimeMap:

    def __init__(self):
        self.data = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.data[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        lst = self.data.get(key, [])
        left, right = 0, len(lst) - 1
        
        current_min = -1

        while left <= right:
            mid = (left + right) // 2
            if lst[mid][0] > timestamp:
                right = mid - 1
            else:
                current_min = mid
                left = mid + 1
        return lst[current_min][1] if current_min != -1 else ""