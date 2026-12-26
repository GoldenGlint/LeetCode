class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack = []

        for char in s:
            if char=='(' or char=='[' or char=='{':
                stack.append(char)
            elif char==')':
                if stack and stack[-1]=='(':
                    stack.pop()
                else:
                    return False
            elif char==']':
                if stack and stack[-1]=='[':
                    stack.pop()
                else:
                    return False
            elif char=='}':
                if stack and stack[-1]=='{':
                    stack.pop()
                else:
                    return False

        if stack:
            return False
        return True

solution = Solution()
print(solution.isValid("()"))
print(solution.isValid("()[]{{}}"))
print(solution.isValid("(]"))
print(solution.isValid("([])"))
print(solution.isValid("([)]"))