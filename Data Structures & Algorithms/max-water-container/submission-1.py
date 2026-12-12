class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxn=0
        i=0
        j=len(heights)-1
        while i<j:
            length=j-i
            min_height=min(heights[i],heights[j])
            cap=length*min_height
            maxn=max(cap,maxn)
            if heights[i]<heights[j]:
                i+=1
            else:
                j-=1
        return maxn