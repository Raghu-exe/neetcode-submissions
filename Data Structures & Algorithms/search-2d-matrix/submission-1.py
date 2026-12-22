class Solution:

    def binarySearch(self, row: List[int], target: int) -> bool:
        
        i = 0
        j = len(row) - 1

        while ( i <= j ):

            mid = i + ( j - i) // 2

            if ( target == row[mid] ):
                return True
            elif ( target < row[mid]):
                j = mid - 1
            else:
                i = mid + 1
        
        return False


    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        for row in matrix:
            if row[-1] < target:
                continue
            else:
                return self.binarySearch(row, target)

        return False
                


        