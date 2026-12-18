class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def good(rate):
            a=0
            for i in range(len(piles)):
                a+=piles[i]//rate
                if piles[i]%rate>0:
                    a+=1
            return a
        l=1
        r=max(piles)
        result=r
        while l<=r:
            mid=(l+r)//2
            if good(mid)<=h:
                result=mid
                r=mid-1
            else:
                l=mid+1
        return result
        
            
