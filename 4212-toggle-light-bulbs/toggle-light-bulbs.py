class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        from collections import deque
        bulbs.sort()
        st=deque()
        ans=[]

        for i in bulbs:
            if st and  st[-1]==i:
                st.pop()

            else:
                st.append(i)

        while st:
            ans.append(st.pop())
            
        ans.reverse()

        return ans     

