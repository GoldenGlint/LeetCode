# 202110 
# 002112
# 201 102
# 102110 002111
# 110112
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        low=0
        mid=0
        high=len(nums)-1
        while mid<=high:
            if nums[mid]==2:
                nums[mid]=nums[high]
                nums[high]=2
                high-=1
            elif nums[mid]==0:
                nums[mid]=nums[low]
                nums[low]=0
                low+=1
                mid+=1
            else: # nums[mid]==1
                nums[mid]=nums[low]
                nums[low]=1
                mid+=1


        return nums

solution = Solution()
print(solution.sortColors([2,0,2,1,1,0]))
print(solution.sortColors([2,0,1]))