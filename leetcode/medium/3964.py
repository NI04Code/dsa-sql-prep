# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        illTracks = [0] * n
        
        for i in range(n):
            v = lights[i]
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                illTracks[left] += 1
                if right + 1 < n:
                    illTracks[right + 1] -= 1
        
        dark = 0
        res = 0
        cov = 0
        
        for ill in illTracks:
            cov += ill
            if cov == 0:
                dark += 1
            else:
                res += (dark + 2) // 3
                dark = 0

        res += (dark + 2) // 3

        return res