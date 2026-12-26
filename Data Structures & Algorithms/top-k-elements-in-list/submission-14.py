class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_freq = defaultdict(int)

        for num in nums:
            nums_freq[num] += 1

        freq_nums = defaultdict(list)

        for num, freq in nums_freq.items():
            freq_nums[freq].append(num)
        
        freq_k = []
        for i in range(len(nums), 0, -1): 
            if len(freq_k) == k:
                break
            if i in freq_nums:
                for j in range(len(freq_nums[i])):
                    freq_k.append(freq_nums[i][j])
        
        
        return freq_k


        
