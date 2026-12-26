class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        counter=1
        low=0
        high=0
        seen=set()
        if(len(s)==0):
            return 0
        while(high<len(s)):
            if s[high] in seen:
                seen.remove(s[low])
                low+=1
            else:
                seen.add(s[high])
                high+=1
                counter=max(counter, high-low)
        return counter

solution=Solution()
print(solution.lengthOfLongestSubstring("abcabcbb"))
print(solution.lengthOfLongestSubstring("bbbbb"))
print(solution.lengthOfLongestSubstring("pwwkew"))


        