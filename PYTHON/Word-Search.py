def dfs(word, index, board, visited, r, c):
    
    
    
    n=len(board)
    m=len(board[0])
    if visited[r][c]:
        return False
    if not board[r][c]==word[index]:
        return False
    if index == len(word)-1:
            return True
    right = False
    left= False
    up = False
    down= False
    visited[r][c]=True
    if(r+1<n):
        right = dfs(word, index+1, board, visited, r+1, c)
    if r-1>=0:
        left = dfs(word, index+1, board, visited, r-1, c)
    if c+1<m:
        up = dfs(word, index+1, board, visited, r, c+1)
    if c-1>=0:
        down = dfs(word, index+1, board, visited, r, c-1)

    if right or left or up or down:
        return True

    visited[r][c]=False
    return False

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        n=len(board)
        m=len(board[0])
        visited= [[0]*m for _ in range(n) ]
        for i in range(n):
            for l in range(m):
                if(dfs(word, 0, board, visited, i, l)):
                    return True
        return False

solution=Solution()
print(solution.exist([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], "ABCCED"))
print(solution.exist([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], "SEE"))
print(solution.exist([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], "ABCB"))