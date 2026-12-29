class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix)-1


        while left <= right:
            mid = (left+right)//2

            if target < matrix[mid][0]:
                right = mid - 1
            elif matrix[mid][-1] < target:
                left = mid + 1
            else:
                break
                
        left = 0
        list_range = matrix[mid]
        right = len(list_range)-1
        print(left, right, list_range)
        while left <= right:
            mid = (left+right)//2

            if list_range[mid] == target:
                return True
            elif list_range[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return False


