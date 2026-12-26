from collections import deque


class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        prefix = ans = i = 0
        mono_qeueue = deque()
        for j, num in enumerate(arr):
            prefix += num
            while mono_qeueue and arr[mono_qeueue[-1]] < num:
                mono_qeueue.pop()
            mono_qeueue.append(j)

            while (j - i + 1) * arr[mono_qeueue[0]] - prefix > k:
                prefix -= arr[i]
                while mono_qeueue[0] <= i:
                    mono_qeueue.popleft()
                i += 1

            ans = max(ans, (j - i + 1))
        return ans