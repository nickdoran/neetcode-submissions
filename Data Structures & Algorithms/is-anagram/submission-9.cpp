class Solution {
public:
    bool isAnagram(string s, string t) {
        bool hasMatch = false;
        int i = 0;
        int j = 0;
        while(i < s.length()){
            j = i;
            hasMatch = false;
            while(j < t.length()){
                if(s[i] == t[j]){
                    s.erase(i, 1);
                    t.erase(j, 1);
                    hasMatch = true;
                    break;
                }
                j++;
            }
            if(!hasMatch){
                return false;
            }
            
        }
        if(s.length() == 0 && t.length() == 0){
            return true;
        }
        return false;
        
    }
};
