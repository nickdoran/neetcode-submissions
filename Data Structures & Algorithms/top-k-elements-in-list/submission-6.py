class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        
        freqList = []
        for _ in range(len(nums) + 1):
            freqList.append([])
        
        for num, count in freq.items():
            freqList[count].append(num)
        
        kfreq = []
        for i in range(len(freqList)-1, 0, -1):
            if len(kfreq) == k:
                break
            for j in range(len(freqList[i])):
                kfreq.append(freqList[i][j])
        return kfreq


            
