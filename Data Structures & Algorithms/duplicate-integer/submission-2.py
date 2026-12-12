class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        n=len(nums)
        compare=[]
        for i in range(n):
            if nums[i] in compare:
                return True
            compare.append(nums[i])
        return False