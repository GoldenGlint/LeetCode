class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        list = []
        ans = [0]*n
        for i in range(len(temperatures)):
            if not list:
                list.append([i, temperatures[i]])
            else:
                while list and temperatures[i]>list[-1][1]:
                    temp=list[-1]
                    ans[temp[0]]=i-temp[0]
                    list.pop()
                list.append([i, temperatures[i]])
            
        return ans

solution=Solution()
print(solution.dailyTemperatures([73,74,75,71,69,72,76,73]))
print(solution.dailyTemperatures([30,40,50,60]))
print(solution.dailyTemperatures([30,60,90]))