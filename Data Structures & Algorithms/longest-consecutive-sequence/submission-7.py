class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if nums==[]:
            return 0
        nums=set(nums)
        best=1
        for cur in nums:
            if cur-1 in nums:
                continue
            length=1
            while cur+1 in nums:
                cur+=1
                length+=1
            best=max(best,length)
        return best