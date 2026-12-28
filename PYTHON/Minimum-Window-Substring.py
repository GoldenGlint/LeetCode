class Solution:
    def minWindow(self, s: str, t: str) -> str:
        reqs={}
        cond=0
        for c in t:
            if c in reqs:
                reqs[c]+=1
                
            else:
                reqs[c]=1
                cond+=1
        sat=0
        freq={}
        low=0
        high=0
        minLen = float('inf')
        minStart = 0
        while(high<len(s)):
            if sat!=cond:
                c=s[high]
                freq[c]=freq.get(c, 0) + 1
                if( c in reqs and freq[c]==reqs[c]):
                    sat+=1
            if sat==cond:
                while sat==cond:
                    if high - low + 1 < minLen:
                        minLen = high - low + 1
                        minStart = low
                    c=s[low]
                    low+=1
                    freq[c]-=1
                    if c in reqs and freq[c]<reqs[c]:
                        sat-=1
                        break
            high+=1
        if minLen == float('inf'):
            return ""

        return s[minStart:minStart + minLen]

solution = Solution()
print(solution.minWindow("ADOBECODEBANC", "ABC"))
print(solution.minWindow("a", "a"))
print(solution.minWindow("a", "aa"))

