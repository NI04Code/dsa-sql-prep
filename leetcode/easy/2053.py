# https://leetcode.com/problems/kth-distinct-string-in-an-array

from collections import defaultdict

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        distinct = defaultdict(int)
        counter = 1
        for s in arr:
            distinct[s] += 1
        
        res = defaultdict(str)
        rank = 1
        for s in arr:
            if distinct[s] == 1:
                res[rank] = s
                rank += 1
        
        return res[k]