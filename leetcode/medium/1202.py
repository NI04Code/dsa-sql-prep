# https://leetcode.com/problems/smallest-string-with-swaps
from collections import deque

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        adj = [[] for _ in range(n)]

        for u, v in pairs:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = [False] * n
        result = list(s)
        for i in range(n):
            if visited[i]:
                continue

            queue = deque([i])
            visited[i] = True
            indices = []
            char = []

            while queue:
                curr = queue.popleft()
                indices.append(curr)
                char.append(s[curr])

                for nbh in adj[curr]:
                    if not visited[nbh]:
                        queue.append(nbh)
                        visited[nbh] = True
            
            indices.sort()
            char.sort()
            for i, c in zip(indices, char):
                result[i] = c
            
        
        return "".join(result)
