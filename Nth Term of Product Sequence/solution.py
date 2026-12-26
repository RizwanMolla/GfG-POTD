class Solution:
    MOD = 1000000007

    def findNthTerm(self, n: int, arr: list[int]) -> int:
        k = len(arr)
        dp = [0] * (n + 1)

        prod = 1
        for i in range(k):
            dp[i] = arr[i] % self.MOD
            prod = (prod * dp[i]) % self.MOD

        dp[k] = prod

        for i in range(k + 1, n + 1):
            prev_sq = (dp[i - 1] * dp[i - 1]) % self.MOD
            inv_oldest = pow(dp[i - k - 1], self.MOD - 2, self.MOD)

            dp[i] = (prev_sq * inv_oldest) % self.MOD

        return dp[n]