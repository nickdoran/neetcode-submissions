class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_numbers = set()
        for num in nums:
            set_numbers.add(num)
        
        max_length = 0
        
        for number in set_numbers:
            if number-1 in set_numbers:
                continue
            counter = 0
            current_number = number
            current_max = 0
            cont = True
            while cont:
                if current_number+counter in set_numbers:
                    current_max += 1
                    counter += 1
                else:
                    cont = False
            max_length = max(max_length, current_max)
        return max_length
            
                
            
            