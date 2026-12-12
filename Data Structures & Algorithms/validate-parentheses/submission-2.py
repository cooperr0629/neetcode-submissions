class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        pairs={'(':')','{':'}','[':']'}
        for i in range(len(s)):
            if s[i]=='[' or s[i]=='{' or s[i]=='(':
                stack.append(s[i])
            else:
                if stack and pairs[stack[-1]]==s[i]:
                    stack.pop()
                else:
                    return False
        return not stack