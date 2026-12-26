class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        seen = {}
        for i in range(len(nums)):
            if target-nums[i] in seen:
                return (seen[target-nums[i]], i)
            else:
                seen[nums[i]]=i


solution = Solution()
print(solution.twoSum([2,7,11,15], 9))