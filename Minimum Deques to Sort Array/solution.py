class Solution:
    def minDeques(self, arr: list[int]) -> int:
        n = len(arr)
        sorted_arr = sorted(arr)
        pos = {x: i for i, x in enumerate(arr)}
        t = [pos[x] for x in sorted_arr]
        left = [-1] * n
        right = [n] * n
        stack = []
        for i in range(n):
            while stack and t[stack[-1]] > t[i]:
                stack.pop()
            if stack:
                left[i] = stack[-1]
            stack.append(i)
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and t[stack[-1]] > t[i]:
                stack.pop()
            if stack:
                right[i] = stack[-1]
            stack.append(i)
        intervals = []
        for i in range(n):
            if left[i] != -1 and right[i] != n:
                intervals.append((left[i], right[i] - 1))
        intervals.sort(key=lambda x: x[1])
        cuts = 0
        last_cut = -1

        for l, r in intervals:
            if last_cut < l:
                last_cut = r
                cuts += 1

        return cuts + 1