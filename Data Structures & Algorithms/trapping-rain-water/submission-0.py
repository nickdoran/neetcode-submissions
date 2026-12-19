class Solution:
    def trap(self, height: List[int]) -> int:
        cur_max = 0
        left = []

        for h in height:
            if cur_max < h:
                cur_max = h
            left.append(cur_max)
            
        cur_max = 0
        right = [0] * len(height)
        for i in range(len(height)-1, -1, -1):
            if cur_max < height[i]:
                cur_max = height[i]
            right[i] = cur_max
        
        total_water = 0
        for i in range(len(height)):
            cur_height =min(left[i], right[i]) - height[i] 
            if cur_height > 0:
                total_water += cur_height
        
        return total_water
            
        