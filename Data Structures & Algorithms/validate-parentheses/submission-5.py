class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        pairs={'{':'}','(':')','[':']'}
        for i in range(len(s)):
            if s[i]=='}' or s[i]==']' or s[i]==')':
                if not stack:
                    return False
                a=stack.pop()
                if pairs[a]!=s[i]:
                    return False
            else:
                stack.append(s[i])
        return not stack