class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []

        pairs = []
        for i in range(len(position)):
            pairs.append([position[i], speed[i]])

        pairs.sort()
        pairs.reverse()
        
        for p, s in pairs:
            # formula to find arrival time (target-position)/speed

            arrival_time = (target-p)/s

            if not stack:
                stack.append(arrival_time)
            else:
                if stack[-1] < arrival_time:
                    stack.append(arrival_time)
        
        return len(stack)


            

        

            




        