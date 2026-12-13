class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def hours(rate):
            total=0
            for i in range(len(piles)):
                a=piles[i]//rate
                rest=piles[i]%rate
                if rest>0:
                    a+=1
                total+=a
            return total
        
        left=1
        right=max(piles)
        while left<right:
            mid=(left+right)//2
            if hours(mid)<=h:
                right=mid
            else:
                left=mid+1
        return left