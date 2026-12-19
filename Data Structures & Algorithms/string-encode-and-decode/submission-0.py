class Solution:

    def encode(self, strs: List[str]) -> str:
        # idea The first number in the string is the number of words. Then lenghs of each str. A delimiter will be bewteen each so we can have multiple digit lenghs. It will be #.

        encoded_string = ""
        joined_strings = "".join(strs) # puts our strings from the list into one string 
        list_length = len(strs) # our first number 
        delimiter = "#" 

        encoded_string = encoded_string + str(list_length) + delimiter # puts in our first number
        for i in range(len(strs)):
            str_length = str(len(strs[i]))
            encoded_string = encoded_string + str_length + delimiter
        encoded_string += joined_strings
        return encoded_string


    def decode(self, s: str) -> List[str]:
        # [hello, world]
        # "2#5#5#helloworld"
        pos = s.find("#")
        list_length = int(s[0:pos]) # The amount of strs in the list

        decoded_list = []

        length_of_strs_list = [] # a list that holds the strs length in place
        
        for _ in range(list_length):
            delimiter_index = s.find("#", pos+1)
            length = int(s[pos+1: delimiter_index]) 
            length_of_strs_list.append(length)
            pos = delimiter_index
        
        pos += 1

        for i in range(list_length):
            start = pos # 6
            end = pos + length_of_strs_list[i] #11
            string = s[start:end]
            decoded_list.append(string)
            pos = end
        
        return decoded_list




