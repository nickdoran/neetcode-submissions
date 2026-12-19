class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        key = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        for ch in s: #[] -- [
            if ch in key:
                if not stack or stack.pop() != key[ch]:
                    return False
            else:
                stack.append(ch)
        return not stack
        


