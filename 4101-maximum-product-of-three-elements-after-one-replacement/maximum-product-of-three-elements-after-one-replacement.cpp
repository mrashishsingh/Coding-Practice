class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        int n = nums.size();

        int max = INT_MIN;
        int secMax = INT_MIN;

        for(int i = 0; i < n; i++){
            int x = abs(nums[i]);
            if(x> max){
                secMax = max;
                max = x;
            }

            else if(x > secMax){
                secMax = x;
            }
        }

        return 1LL * max * secMax * 100000;
    }
};