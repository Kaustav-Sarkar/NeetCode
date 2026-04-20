class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # binary search in the row space, once you find the row, search it like an arr
        ROW, COL = len(matrix), len(matrix[0])
        top = 0
        bot = ROW-1
        while(top<=bot):
            mid = (top+bot)//2
            if target<matrix[mid][0]:
                bot = mid-1
            elif target>matrix[mid][-1]:
                top = mid+1
            else:
                targetRow = matrix[mid]
                l,r = 0, COL-1
                while l<=r:
                    m = (l+r)//2
                    if target == targetRow[m]:
                        return True
                    elif target<targetRow[m]:
                        r = m-1
                    else:
                        l = m+1
                break
        return False