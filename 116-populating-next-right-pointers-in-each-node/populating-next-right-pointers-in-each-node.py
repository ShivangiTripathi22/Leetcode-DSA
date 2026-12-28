from collections import deque

class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
            return None 

        q = deque([root])

        while q:
            level = len(q)
            
            for i in range(level):
                node = q.popleft()
                
                if i < level - 1:   # true-- next child exist
                    node.next = q[0]   # false -- node.next points to none

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

        return root
