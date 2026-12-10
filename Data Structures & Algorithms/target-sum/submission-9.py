class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        total = 0

        for i in nums:
            total+=abs(i)
        if target>total:
            return 0
        
        count = 0
        dp = [[0]*(2*total+1) for _ in range(n+1)]
        
        dp[0][total] = 1
        
        for i in range(1,n+1):
            for j in range(2*total+1):
                if 2*total+1>j-nums[i-1] >=0:
                    dp[i][j] += dp[i-1][j-nums[i-1]]
                if 0<=nums[i-1] + j < 2*total+1:
                    dp[i][j] += dp[i-1][j+nums[i-1]]
        #print(dp)
        return dp[n][target+total]  