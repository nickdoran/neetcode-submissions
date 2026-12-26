class Solution:

    def encode(self, strs: List[str]) -> str:
        # ["Hello", "World"] 5#Hello5#World

        encoded_str = ""
        
        for s in strs:
            length = len(s)
            encoded_str = encoded_str + str(length) + "#" + s
        return encoded_str


        

    def decode(self, s: str) -> List[str]:
        # 5#Hello5#World ["Hello", "World"]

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
            
            
            
        
            
            

