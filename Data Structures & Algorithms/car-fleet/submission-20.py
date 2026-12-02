class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        position_speed = sorted(zip(position, speed), key=lambda x: x[0], reverse=True)

        current_max_time = 0 
        count = 0
        for pos, speed in position_speed:
            time = (target - pos) / speed
            if time > current_max_time:
                current_max_time = time
                count += 1
        return count