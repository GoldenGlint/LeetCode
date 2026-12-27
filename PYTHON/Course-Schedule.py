def dfs( graph, visited, num):
    if visited[num]==1:
        return False
    if visited[num]==2:
        return True
    visited[num]=1
    for neighbour in graph[num]:
        if not dfs( graph, visited, neighbour):
            return False
    visited[num]=2
    return True

class Solution:
   

    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        visited=[0]*numCourses
        for a, b in prerequisites:
            graph[b].append(a)
        for i in range(numCourses):
            if not dfs(graph, visited, i):
                return False
        return True

solution =Solution()
print(solution.canFinish(2, [[1,0]]))
print(solution.canFinish(2, [[1,0],[0,1]]))
    