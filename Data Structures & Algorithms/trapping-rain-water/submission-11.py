class Solution:
    def trap(self, height: List[int]) -> int:
        max_right_borders = [0] * len(height) 
        max_left_borders = [0] * len(height) 

        current_max = 0
        for i in range(len(height)):
            max_left_borders[i] = current_max
            current_max = max(current_max, height[i])

        current_max = 0
        for i in range(len(height) - 1, -1, -1):
            max_right_borders[i] = current_max
            current_max = max(current_max, height[i])
        
        # print(max_left_borders, max_right_borders)

        output = 0
        for i in range(len(height)):
            # print("bar ", i, "will trap: ", min(max_left_borders[i], max_right_borders[i]) - height[i])
            output += max(min(max_left_borders[i], max_right_borders[i]) - height[i], 0)
        return output


# how much water is trapped in each bar