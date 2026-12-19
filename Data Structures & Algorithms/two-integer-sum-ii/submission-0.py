class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while True:
            difference = numbers[right] + numbers[left]
            if difference > target:
                right -= 1
            elif difference < target:
                left += 1
            else:
                return [left+1, right+1]
