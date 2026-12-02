class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        stack = []

        for i, height in enumerate(heights):
            index_to_push = i
            while stack and height < stack[-1][1]:
                # print("current stack", stack, "current i", i)
                index_to_push, h = stack.pop()
                # print(index_to_push, h, i, h * (i - index_to_push))
                # print("adding new max area for", h, "from", index_to_push, "to", i)
                max_area = max(max_area, h * (i - index_to_push))
                # print()
            stack.append((index_to_push, height))
        
        print(stack)
        for index, h in stack:
            max_area = max(max_area, h * (len(heights) - index))

        return max_area


# we need to know until when a height will be extended