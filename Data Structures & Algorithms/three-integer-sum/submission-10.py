class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)
        
        output = []

        for i, fixed in enumerate(sorted_nums):
            if i > 0 and sorted_nums[i] == sorted_nums[i-1]: 
                continue
            # -2, -1, 0, 1, 2, 3 
            left = i+1
            right = len(sorted_nums)-1
            while left < right:   

                total = fixed + sorted_nums[left] + sorted_nums[right]   

                if 0 == total:
                    output.append([fixed, sorted_nums[left], sorted_nums[right]])
                    right -= 1
                    left += 1
                    while sorted_nums[left] == sorted_nums[left-1] and left < right:
                        left += 1                                                
                elif total > 0:
                    right -= 1
                else:
                   left += 1
                    
        return output
        