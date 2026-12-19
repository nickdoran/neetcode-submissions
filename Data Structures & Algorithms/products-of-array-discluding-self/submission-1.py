class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1]
        
        cur_product = 1
        for i in range(len(nums)-1):
            cur_product = cur_product * nums[i]
            left.append(cur_product)
        
        cur_product = 1

        for i in range(len(nums)-1, 0, -1):
            cur_product = cur_product * nums[i]
            left[i-1] = left[i-1] * cur_product

        return left            

