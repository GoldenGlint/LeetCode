from collections import deque

def bfs(grid, q, n, m):
    counter=-1
    dir=[[0,1], [0, -1], [1, 0], [-1, 0]]
    while q:
        k=len(q)
        counter+=1
        for i in range(k):
            r, c = q.popleft()
            for ar, ac in dir:
                nr=r+ar
                nc=c+ac
                if(nr>=0 and nr<n and nc>=0 and nc<m and grid[nr][nc]==1):
                    grid[nr][nc]=2
                    q.append([nr, nc])
    for i in range(n):
        for l in range(m):
            if grid[i][l]==1:
                counter=-1
                
    return counter


class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        q=deque([])
        counter=0
        sole=False
        for i in range(n):
            for l in range(m):
                if grid[i][l]==2:
                    q.append([i, l])
                if grid[i][l]==1:
                    sole=True

        if not q and sole:
            return -1
        if not q:
            return 0
        return bfs(grid, q, n, m)


solution=Solution()
print(solution.orangesRotting([[2,1,1],[1,1,0],[0,1,1]]))
print(solution.orangesRotting([[2,1,1],[0,1,1],[1,0,1]]))
print(solution.orangesRotting([[0,2]]))