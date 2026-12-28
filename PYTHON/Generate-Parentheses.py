
def solve(str, open, close, n, ans):
    if open==n and close==n:
        ans.append(str)
        return
    if open<n:
        solve(str+"(", open+1, close, n, ans)
    if close<open:
        solve(str+")", open, close+1, n, ans)
    

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        ans=[]
        solve("", 0, 0, n, ans)
        return ans
solution=Solution()
print(solution.generateParenthesis(3))
print(solution.generateParenthesis(1))