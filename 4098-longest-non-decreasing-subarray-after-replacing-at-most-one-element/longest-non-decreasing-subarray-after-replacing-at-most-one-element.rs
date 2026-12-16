impl Solution {
    pub fn longest_subarray(nums: Vec<i32>) -> i32 {
        let (n, mut i, mut k) = (nums.len(), 0usize, 1usize);
        let (mut m, mut rslt, mut r, mut d) = (1, 0, true, nums[i]);
        while k < n {
            if nums[k] >= d {d = nums[k]; m += 1; k += 1;}
            else if r {
                r = false;
                if m == 1 || (nums[k-2] <= nums[k]) {d = nums[k];}
                else {m += 1; d = nums[k-1]; k += 1;}
            }
            else {rslt = rslt.max(m); i += 1; d = nums[i]; k = i + 1; m = 1; r = true;}
        }
        rslt.max(m)  
    }
}