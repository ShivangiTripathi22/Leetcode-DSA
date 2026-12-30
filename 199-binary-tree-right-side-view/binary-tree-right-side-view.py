# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        from collections import deque
        q=deque([root])
        ans=[]
        
        if not root:
            return []

        while(q):
            level=len(q)

            for i in range(level):
                node=q.popleft()
                
                if i==level-1:
                    ans.append(node.val)

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

        return ans

