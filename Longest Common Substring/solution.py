class Solution:
    def longCommSubstr(self, s1: str, s2: str) -> int:
        n, m = len(s1), len(s2)

        prev = [0] * (m + 1)
        ans = 0

        for i in range(1, n + 1):
            curr = [0] * (m + 1)

            for j in range(1, m + 1):
                if s1[i - 1] == s2[j - 1]:
                    curr[j] = 1 + prev[j - 1]
                    ans = max(ans, curr[j])

            prev = curr

        return ans