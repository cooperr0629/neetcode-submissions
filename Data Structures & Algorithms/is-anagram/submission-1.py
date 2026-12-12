class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s = ''.join(sorted(s))
        t = ''.join(sorted(t))
        for i in range(max(len(s),len(t))):
            if len(s)!=len(t):
                return False
            if s[i]==t[i]:
                continue
            if s[i]!=t[i]:
                return False
        return True
