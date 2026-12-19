/*
given: array of ints
given a target int

*/

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        vector<int> twoNums;
        for(int i = 0; i < nums.size()-1; i++) {
            for(int j = i+1; j < nums.size(); j++){
                if((nums[i] + nums[j]) == target){
                twoNums.push_back(i); 
                twoNums.push_back(j); 
                return twoNums;
                }
            }
        }
        return twoNums;
    }
};
