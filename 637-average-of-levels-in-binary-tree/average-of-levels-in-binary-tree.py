# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def averageOfLevels(self, root: TreeNode | None) -> list[float]:

        from collections import deque
        q=deque([root])

        if not root:
            return[]
            
        result=[]

        while(q):
            level=len(q)
            current=0
            
            for _ in range(level):
                node=q.popleft()
                current =current+node.val

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)
                
            result.append(current/level)

        return result