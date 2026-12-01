# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        output = []
        q = deque([root])
        while q:
            # level = []
            length = len(q)
            for i in range(length):
                node = q.popleft()
                # level.append(node.val)

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            output.append(node.val)

            # output.append(level[-1])

        return output

# bfs