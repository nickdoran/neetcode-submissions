class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        tuplesToStrs = {}
        for i in range(len(strs)):
            listCounter = [0] * 26
            for ch in strs[i]:
                incrementIndex = ord(ch) - ord('a')
                listCounter[incrementIndex] += 1
            tupleCounter = tuple(listCounter)
            if not tupleCounter in tuplesToStrs:
                tuplesToStrs[tupleCounter] = []
            tuplesToStrs[tupleCounter].append(strs[i])

        groupedAnagrams = []
        for anagramList in tuplesToStrs.values():
            groupedAnagrams.append(anagramList)
        
        return groupedAnagrams

            

            
