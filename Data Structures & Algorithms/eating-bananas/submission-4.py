class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # The max speed you can have is the max pile.
        # The min speed you can ahve is 1.
        # Idea: 
        # Find the max value in in the piles.
        # do a binary search on the values 1 - max
        # For each value, check what the end time would be for eating all the piles
        # Then check, if we ate too slow, we check the left side of mid.
        # Else, if we ate too fast, we check left side.

        

        def calculate_hours(speed) -> int:
            hours = 0
            for pile in piles:
                hours = hours + -(-pile//speed)
                
            return hours

        max_speed = max(piles)

        left_speed = 1
        right_speed = max_speed
        print(max_speed)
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




        