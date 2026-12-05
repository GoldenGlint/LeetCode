#include <iostream>
#include <vector>
#include <unordered_map>
#include <unordered_set>
#include <algorithm>

using namespace std;


class Solution{
    public:
    int rob(vector<int> &nums){
        vector<int> dp(nums.size(), 0);
        if(nums.size()==0){
            return 0;
        }
        dp[0]=nums[0];
        if(nums.size()>1){
            dp[1]=max(nums[0], nums[1]);
        }
        for(int i=2; i<nums.size(); i++){
            dp[i]=max(dp[i-1], dp[i-2]+nums[i]);
        }
        return dp[nums.size()-1];
    }
};


int main(){
    vector<int> nums = {1, 2, 3, 1};
    vector<int> nums1 = {2, 7, 9, 3, 1};
    Solution sol;
    cout<<sol.rob(nums)<<endl;
    cout<<sol.rob(nums1)<<endl;


}