class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        freq=[0]*26
        if(len(s)!=len(t)):
            return False

        for letter in s:
            freq[ord(letter)-ord('a')]+=1
        for letter in t:
            freq[ord(letter)-ord('a')]-=1

        for val in freq:
            if val!=0:
                return False

        return True


solution = Solution()
print(solution.isAnagram("anagram", "nagaram"))
print(solution.isAnagram("rat", "car"))

