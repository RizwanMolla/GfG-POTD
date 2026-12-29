from collections import Counter
class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        # code here
        d = Counter(arr)
        return max(d.values())