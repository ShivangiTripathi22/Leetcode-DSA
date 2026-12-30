class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        from collections import Counter
        ans=[]
        table=Counter(arr)
        for ch,i in table.items():
            if i==1:
                ans.append(ch)

        
        if len(ans)>=k:
            return ans[k-1]

        else:
            return ""

            