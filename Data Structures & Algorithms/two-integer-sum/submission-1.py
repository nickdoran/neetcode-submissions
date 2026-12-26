class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        partners = {} # partner : index of partner

        for i, num in enumerate(nums):
            if target-num in partners:
                return [partners[target-num], i]
            else:
                partners[num] = i
    

