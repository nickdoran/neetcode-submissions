class Solution:
    def findMin(self, nums: List[int]) -> int:
        # [1,2,3,4,5]x [2,3,4,5,1] [3,4,5,1,2] [,4,5,1,2,3] [5,1,2,3,4] 

        left = 0
        right = len(nums)-1
        while left <= right:
            mid = (left+right) //2
            if nums[left] <= nums[right]: # for if its only one element, or in order
                return nums[left]
            elif nums[left] < nums[mid]:
                left = mid + 1
            else: # nums[left] > nums[mid]: we dont need to check for ==, because all values are unique and will never ==
                # for this case, our min has to be mid, but not left so inslusive of left+1 to mid
                left += 1
                right = mid + 1

        #[4,5,0,1,2,3] # mid 2
        # [5, 0] # mid 

                