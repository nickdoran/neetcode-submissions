class Solution:

    def encode(self, strs: List[str]) -> str:
        # ["Hello", "World"] 5#Hello5#World

        parts = []
        
        for s in strs:
            parts.append(str(len(s)) + "#" + s)
        return "".join(parts)


        

    def decode(self, s: str) -> List[str]:
        strs = [] 
        count = "" 
        i = 0 
        str_length = len(s)
        while i <  str_length:
            while s[i] != "#":
                count = count +s[i]
                i += 1
            i += 1
            count = int(count)
            strs.append(s[i:i+count])
            
            i = i+count
            count = ""
        
        
        return strs
            
            
            
        
            
            

