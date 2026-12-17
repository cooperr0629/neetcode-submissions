class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        l=0
        r=m*n-1
        while l<=r:
            mid=(l+r)//2
            a=mid//n
            b=mid%n
            if matrix[a][b]==target:
                return True
            elif matrix[a][b]<target:
                l=mid+1
            else:
                r=mid-1
        return False
