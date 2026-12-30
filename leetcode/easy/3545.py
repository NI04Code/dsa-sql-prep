# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters

from collections import defaultdict

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        n = len(s)

        sumChar = defaultdict(int)
        totalDist = 0
        for i in range(n):
            if sumChar[s[i]] == 0:
                totalDist += 1
            sumChar[s[i]] += 1
        
        diff = totalDist - k

        if diff <= 0:
            return 0
        else:
            res = 0
            for k, v in sorted(sumChar.items(), key=lambda x: x[1]):
                res += v
                diff -= 1
                if diff == 0:
                    return res