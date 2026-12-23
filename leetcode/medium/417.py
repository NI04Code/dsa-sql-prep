# https://leetcode.com/problems/pacific-atlantic-water-flow

class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        m = len(heights); n = len(heights[0])
        visitPacific = [[False] * n for _ in range(m)]
        visitAtlantic = [[False] * n for _ in range(m)]
        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        def dfs(row, col, visited):
            currCell = heights[row][col]
            visited[row][col] = True
            for a, b in directions:
                nextRow = row + a; nextCol = col + b

                if (0 <= nextRow < m and 0 <= nextCol < n 
                    and not visited[nextRow][nextCol]
                    and heights[nextRow][nextCol] >= currCell):

                    visited[nextRow][nextCol] = True
                    dfs(nextRow, nextCol, visited)
        
        for r in range(m):
            dfs(r, 0, visitPacific)
            dfs(r, n-1, visitAtlantic)
        for c in range(n):
            dfs(0, c, visitPacific)
            dfs(m-1, c, visitAtlantic)
        
        return [[i, j] for i in range(m) for j in range(n) if visitPacific[i][j] and visitAtlantic[i][j]]



        