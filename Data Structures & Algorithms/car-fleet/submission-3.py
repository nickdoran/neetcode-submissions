class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        pairs = sorted(list(zip(position, speed)), key=lambda x: x[0], reverse=True)
        

        for p,s in pairs:
            arrival_time = (target-p) / s
            if not stack:
                stack.append(arrival_time)
            elif stack[-1] < arrival_time:
                stack.append(arrival_time)
                

        return len(stack)
            
        