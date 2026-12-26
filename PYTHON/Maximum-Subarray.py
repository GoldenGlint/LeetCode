class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        matrix = [0]*n
        matrix[0]=nums[0]
        for i in range(1, n):
            matrix[i]=max(matrix[i-1]+nums[i], nums[i])
        return max(matrix)

solution=Solution()
print(solution.maxSubArray([-2,1,-3,4,-1,2,1,-5,4]))
print(solution.maxSubArray([1]))   
print(solution.maxSubArray([5,4,-1,7,8]))        
# dp[i][l] means max from subarray index i to l included. 