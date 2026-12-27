class Solution:
    def getMinDiff(self, arr: list[int], k: int) -> int:
        arr.sort()
        max_diff = arr[-1] - arr[0]
        if max_diff <= k:
            return max_diff
        lowest = arr[0] + k
        highest = arr[-1] - k
        i = 0
        while arr[i + 1] < k:
            i += 1
        for i in range(i, len(arr) - 1):
            low = min(lowest, arr[i + 1] - k)
            high = max(highest, arr[i] + k)
            if (diff := high - low) < max_diff:
                max_diff = diff
        return max_diff