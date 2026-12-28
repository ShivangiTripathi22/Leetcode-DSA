"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution:
    def connect(self, root: 'Node') -> 'Node':
        from collections import deque
        q=deque([root])

        if not root:
            return None

        while(q):
            level=len(q)

            for i in range(level):
                node=q.popleft()

                if i<level-1:
                    node.next=q[0]
                
                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

        return root