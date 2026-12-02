class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        matrix.reverse()
        m=len(matrix)
        # n=len(matrix[0])

        for i in range(m):
            for j in range(i):
                matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]
        return matrix 