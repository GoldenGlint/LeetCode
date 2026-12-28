def getPrefix(x, prefix, coins):
    low=0
    high=len(prefix)-1
    i=-1
    while(low<=high):
        middle=(low+high)//2
        if coins[middle][0]<=x:
            low=middle+1
            i=middle
        else:
            high=middle-1
    if i==-1:
        return 0

    total=0
    if i > 0:
        total = prefix[i - 1]

        
    l,r,c=coins[i]
    total+=(min(r, x)-l+1)*c
    return total

class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        coins.sort()
        n=len(coins)
        prefix=[0]*n
        p=0
        for coin in coins:
            l,r,c=coin
            if p==0:
                prefix[p]=(r-l+1)*c
            else:
                prefix[p]=prefix[p-1]+(r-l+1)*c
            p+=1
        ans=0
        for l,r,c in coins:
            ans=max(ans, getPrefix(l+k-1, prefix, coins)-getPrefix(l-1, prefix, coins))
            ans=max(ans, getPrefix(r, prefix, coins) - getPrefix(r-k, prefix, coins))

        return ans
solution=Solution()
print(solution.maximumCoins([[8,10,1],[1,3,2],[5,6,4]], 4))
print(solution.maximumCoins([[1,10,3]], 2))