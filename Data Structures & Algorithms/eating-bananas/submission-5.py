class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        def calculate_hours(speed) -> int:
            hours = 0
            for pile in piles:
                hours = hours + -(-pile//speed)
                
            return hours

        max_speed = max(piles)

        left_speed = 1
        right_speed = max_speed
        while left_speed <= right_speed:
            mid_speed = (left_speed+right_speed) // 2 
            if mid_speed == 0:
                return left_speed
            cur_hours = calculate_hours(mid_speed)
            if cur_hours > h:
                left_speed = mid_speed + 1
            else:
                right_speed = mid_speed - 1
        return left_speed




        