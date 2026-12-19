class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        

        for token in tokens:
            if token == "+":
                right = stack.pop()
                left = stack.pop()
                stack.append(left+right)
            elif token == "-":
                right = stack.pop()
                left = stack.pop()
                stack.append(left-right)
            elif token == "*":
                right = stack.pop()
                left = stack.pop()
                stack.append(left*right)
            elif token == "/":
                right = stack.pop()
                left = stack.pop()
                q = left//right
                if q < 0 and left%right != 0:
                    stack.append(q+1)
                else:
                    stack.append(q)
            else:
                stack.append(int(token))
        return stack.pop()
            
                
                