class Solution:
    def climbStairs(self, n: int) -> int:
        #num ways to reach 
        #numWays(k) = number of ways to climb k stairs
        #numWays(0) = 1
        #numWays(1) = 1
        #numWays(k) = numWays(k-1) + numWays(k-2)
        memo = []
        for i in range(n+1):
            if i <= 1:
                memo.append(1);
            else:
                memo.append(memo[i-1]+memo[i-2])
        return memo[n]
