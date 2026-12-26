import math

class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        low=1
        high=max(piles)
        a=high
        while(low<=high):
            cur=(high+low)//2
            ans=sum(math.ceil(num/cur) for num in piles)
            if ans<=h:
                a=min(a, cur)
                high=cur-1
            else:
                low=cur+1
        return a

solution=Solution()
print(solution.minEatingSpeed([3,6,7,11], 8))
print(solution.minEatingSpeed([30,11,23,4,20], 5))
print(solution.minEatingSpeed([30,11,23,4,20], 6))