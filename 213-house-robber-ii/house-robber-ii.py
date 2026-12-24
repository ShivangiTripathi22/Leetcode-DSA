class Solution:
    def helper(self,nums,st,end):
        n=len(nums)
        dp=[0]*(n-1)
        dp[0]=nums[st]
        dp[1]=max(nums[st],nums[st+1])

        for i in range(st+2,end+1):
            j = i - st
            dp[j]=max(dp[j-1],dp[j-2]+nums[i])

        return dp[n-2]

    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]

        if n==2:
            return max(nums[0],nums[1])

        return max(self.helper(nums,0,n-2),self.helper(nums,1,n-1))
        