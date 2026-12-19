class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        
        sortedFreq = sorted(freq, key=freq.get, reverse=True)

        kfreq = []
        for i in range(k):
            kfreq.append(sortedFreq[i])
        return kfreq
