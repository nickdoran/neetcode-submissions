class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        left = []
        product = None

        for num in nums:
            if product == None:
                left.append(0)
                product = nums[0]
                continue
            left.append(product)
            product = product * num

        left_i = len(left) - 1
        product = None

        for num in reversed(nums):
            if product == None:
                product = nums[-1]
                left_i -= 1
                continue
            if left_i != 0:
                left[left_i] = left[left_i] * product
            else:
                left[left_i] = product
            product = product * num
            left_i -= 1

        return left




