class Solution:
    def minDecreasingSub(self, arr):
        tails = []
        for a in arr:
            i = bisect_right(tails, a)
            if i == len(tails):
                tails.append(a)
            else:
                tails[i] = a
        return len(tails)