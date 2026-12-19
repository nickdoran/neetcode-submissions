class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height)-1

        l_max = 0
        r_max = 0
        total_water = 0
        while left < right:
            if height[left] > l_max: 
                l_max = height[left]
            if height[right] > r_max: 
                r_max = height[right]

            if l_max <= r_max:
                total_water = total_water + l_max - height[left]
                left += 1
            else:
                total_water = total_water + r_max - height[right]
                right -= 1
        return total_water
            

            


