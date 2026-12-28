def build(str, digits, index, length, ans, numbers):
    if len(str)==length:
        ans.append(str)
        return
    char = numbers[digits[index]]
    for c in char:
        str+=c
        build(str, digits, index+1, length, ans, numbers)
        str=str[:-1]


class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        numbers = {'2':['a','b','c'],'3':['d','e','f'],'4':['g','h','i'],'5':['j','k','l'],'6':['m','n','o'],'7':['p','q','r', 's'],'8':['t','u','v'],'9':['w','x','y','z']}
        ans = []
        build("", digits, 0, len(digits), ans, numbers)
        return ans

solution=Solution()
print(solution.letterCombinations("23"))
print(solution.letterCombinations("2"))