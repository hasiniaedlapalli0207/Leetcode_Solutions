class Solution(object):
    def spiralOrder(self, matrix):
        m = len(matrix)
        n = len(matrix[0])

        t = 0
        l = 0
        r = n-1
        b = m-1
        result=[]

        while l<=r and t<=b:
            for j in range(l, r+1):
                result.append(matrix[t][j])
            t += 1
            
            for i in range(t, b+1):
                result.append(matrix[i][r])
            r -= 1

            if t <= b:
                for j in range(r, l-1, -1):
                    result.append(matrix[b][j])
                b -= 1

            if l <= r:
                for i in range(b, t-1, -1):
                    result.append(matrix[i][l])
                l += 1

        return result