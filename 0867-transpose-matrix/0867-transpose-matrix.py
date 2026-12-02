class Solution(object):
    def transpose(self, matrix):
        m = len(matrix)
        n = len(matrix[0])

        res = []

        for l in range(n):
            row = []
            for j in range(m):
                row.append(matrix[j][l])
            res.append(row)

        return res