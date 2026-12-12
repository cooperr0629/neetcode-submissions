class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window=set()
        left=0
        sum_max=0
        for right in range(len(s)):
            while s[right] in window:
                window.remove(s[left])
                left+=1
            window.add(s[right])
            sum_max=max(sum_max,right-left+1)
        return sum_max