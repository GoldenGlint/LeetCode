class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort()

        results=[intervals[0]]

        for i in range(1, len(intervals)):
            if(intervals[i][0]<=results[-1][1]):
                start=results[-1][0]
                ending=max(results[-1][1], intervals[i][1])
                results[-1]=[start, ending]
            else:
                results.append(intervals[i])

        return results


solution=Solution()
print(solution.merge([[1,3],[2,6],[8,10],[15,18]]))

print(solution.merge([[1,4],[4,5]]))

print(solution.merge([[4,7],[1,4]]))

