class Solution:
    
    def ways(self,n,dp):
        if n<=3:
            return n

        if dp[n]!=-1:
            return dp[n]

        dp[n]=self.ways(n-1,dp)+self.ways(n-2,dp)
        return dp[n]

    def climbStairs(self, n : int) -> int:
        dp=[-1]*(n+1)
        return self.ways(n,dp)