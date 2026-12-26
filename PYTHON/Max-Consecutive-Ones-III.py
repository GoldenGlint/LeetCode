class Solution(object):
    def longestOnes(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n=len(nums)
        low=0
        high=0
        amount=0
        ans=0
        while high<n:
            if nums[high]==0:
                if amount<k:
                    amount+=1
                    high+=1
                    ans=max(ans, high-low)
                else:
                    while nums[low]!=0:
                        low+=1
                    amount-=1
                    low+=1
            else:
                high+=1
                ans=max(ans, high-low)
        return ans

solution = Solution()
print(solution.longestOnes([1,1,1,0,0,0,1,1,1,1,0], 2))
print(solution.longestOnes([0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1],3))