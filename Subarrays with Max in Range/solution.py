class Solution:
    def countSubarrays(self, arr, l, r):
        def at_most(bound):
            total = 0
            streak = 0
            for x in arr:
                if x <= bound:
                    streak += 1
                    total += streak
                else:
                    streak = 0
            return total

        return at_most(r) - at_most(l - 1)