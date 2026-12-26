class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        count_dict = defaultdict(list)

        for s in strs:
            counts = [0] * 26
            for ch in s:
                counts[ord(ch)-ord('a')] += 1
            
            count_dict[tuple(counts)].append(s)
    
        return list(count_dict.values())

        
