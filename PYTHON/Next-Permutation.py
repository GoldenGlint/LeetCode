class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        pivot=float('-inf')
        for i in range (len(nums)-1):
            if nums[i+1]>nums[i]:
                pivot=i
        if pivot==float('-inf'):
            left=0
            right=len(nums)-1
            while(left<right):
                temp=nums[left]
                nums[left]=nums[right]
                nums[right]=temp
                left+=1
                right-=1
        else:
            swapper=0
            swapval=float('inf')
            for i in range(pivot+1, len(nums)):
                if nums[i]>nums[pivot] and nums[i]<=swapval:
                    swapper=max(swapper, i)
                    swapval=nums[i]

            temp=nums[pivot]
            nums[pivot]=nums[swapper]
            nums[swapper]=temp
            left=pivot+1
            right=len(nums)-1
            while(left<right):
                temp=nums[left]
                nums[left]=nums[right]
                nums[right]=temp
                left+=1
                right-=1
        return nums

solution=Solution()
print(solution.nextPermutation([1,2,3]))
print(solution.nextPermutation([3,2,1]))
print(solution.nextPermutation([1,1,5]))
print(solution.nextPermutation([1, 3, 7, 5, 4, 2]))
