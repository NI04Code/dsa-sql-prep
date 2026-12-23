# https://leetcode.com/problems/evaluate-division

from collections import defaultdict, deque
class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List
    [List[str]]) -> List[float]:
        graph = defaultdict(list)
        for (a, b), val in zip(equations, values):
            graph[a].append((b, val))
            graph[b].append((a, 1/val))
        
        def bfs(src, dest):
            if src not in graph or dest not in graph:
                return -1.0
            if src == dest:
                return 1.0
            
            queue = deque([(src, 1.0)])
            visited = {src}

            while queue:
                node, w = queue.popleft()
                if dest == node:
                    return w
                
                for nbh, nbh_w in graph[node]:
                    if nbh not in visited:
                        queue.append((nbh, w * nbh_w))
                        visited.add(nbh)

            return -1.0
        
        return [bfs(a,b) for a, b in queries]

        