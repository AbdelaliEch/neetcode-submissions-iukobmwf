class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        stack = []

        for i, height in enumerate(heights):
            index_to_push = i
            while stack and height < stack[-1][1]:
                index_to_push, h = stack.pop()
                max_area = max(max_area, h * (i - index_to_push))
            stack.append((index_to_push, height))
        
        for index, h in stack:
            max_area = max(max_area, h * (len(heights) - index))

        return max_area


