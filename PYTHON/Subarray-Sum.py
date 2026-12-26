class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        seen={}
        seen[0]=1
        prefix=0
        ans=0
        for num in nums:
            prefix+=num
            if prefix-k in seen:
                ans+=seen[prefix-k]
            if prefix in seen:
                seen[prefix]+=1
            else:
                seen[prefix]=1
        return ans

solution=Solution()
print(solution.subarraySum([1,1,1], 2))
print(solution.subarraySum([1,2,3], 3))

