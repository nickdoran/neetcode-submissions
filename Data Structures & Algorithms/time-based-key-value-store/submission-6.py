class TimeMap:

    def __init__(self):
        self.time_dict = defaultdict(list) # Will contain tuples in the list


    def set(self, key: str, value: str, timestamp: int) -> None:
        self.time_dict[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        left = 0        
        right = len(self.time_dict[key])-1
        history = self.time_dict[key]

        while left <= right:
            mid = (left+right)//2
            mid_time, mid_value = history[mid]
            if mid_time == timestamp:
                return mid_value
            elif mid_time < timestamp:
                left = mid + 1
            else:
                right = mid - 1
        if right == -1:
            return ""
        return history[right][1]

# [1,2]
# left 0, mid 0, right 1    timestamp 2



