from collections import deque

def bfs(pair, visited, grid, n, m):
    queue=deque([pair])
    dir=[[1, 0], [-1, 0], [0, 1], [0, -1]]
    visited[pair[0]][pair[1]] = 1
    while queue:
        r, c=queue.popleft()
        for x, y in dir:
            nr=x+r
            nc=y+c
            temp=[nr, nc]
            if nr>=0 and nr<n and nc>=0 and nc<m and visited[temp[0]][temp[1]]==False and grid[temp[0]][temp[1]]=="1":
                visited[nr][nc] = 1
                queue.append(temp)



class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n=len(grid)
        m=len(grid[0])
        islands=0
        visited=[[0]*m for _ in range(n)]
        for i in range(n):
            for l in range(m):
                if grid[i][l]=="1" and not visited[i][l]:
                    bfs([i, l], visited, grid, n, m)
                    islands+=1
        return islands

solution=Solution()
grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
grid1 = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
print(solution.numIslands(grid))
print(solution.numIslands(grid1))