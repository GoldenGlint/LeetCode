class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        freq = [0]*26
        groups={}
        for str in strs:
            for char in str:
                freq[ord(char)-ord('a')]+=1
            key=tuple(freq)
            if key in groups:
                groups[key].append(str)
            else:
                groups[key]=[str]
            freq=[0]*26
        return list(groups.values())




solution = Solution()
print(solution.groupAnagrams(["eat","tea","tan","ate","nat","bat"]))
print(solution.groupAnagrams(["a"]))
print(solution.groupAnagrams([]))



