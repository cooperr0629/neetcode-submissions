class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result=set()
        for j in range(1,len(nums)-1):
            i=0
            k=len(nums)-1
            while i<j and j<k:
                if nums[i]+nums[j]+nums[k]==0:
                    result.add((nums[i],nums[j],nums[k]))
                    i+=1
                    k-=1
                elif nums[i]+nums[j]+nums[k]>0:
                    k-=1
                elif nums[i]+nums[j]+nums[k]<0:
                    i+=1
        return [list(t) for t in result]
