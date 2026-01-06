# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:
        from collections import deque
        q= deque([root])
        level =1
        max_sum= float('-inf')
        ans_level=1
        while q:
            curr=0
            size= len(q)

            for _ in range(size):
                node= q.popleft()
                curr += node.val

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            if curr > max_sum:
                max_sum= curr
                ans_level= level
            level +=1

        return ans_level