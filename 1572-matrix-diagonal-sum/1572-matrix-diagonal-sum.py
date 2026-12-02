class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        n=len(mat)
        sum=0
        # for i in range(n):
        #     for j in range(n):

        #         if i==j or i+j==n-1:
        #             sum+=mat[i][j]
        # return sum

        for i in range(len(mat)):
            sum+=mat[i][i]
            sum+=mat[i][n-1-i]

        if n%2==1:
            sum-=mat[n//2][n//2]
    

        return sum
            