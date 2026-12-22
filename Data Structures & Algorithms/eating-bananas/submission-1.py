class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def hours_need(speed: int) -> int:
            hours = 0
            max_speed = 0
            for pile in piles:
                hours = hours + -(-(pile) // speed)
            return int(hours)
            
        left = 1
        right = max(piles)
        while left <= right:
            mid = (left+right)//2
            hours = hours_need(mid)
            if h >= hours:
                right = mid - 1
            else:
                left = mid + 1
            
        


        
        return left