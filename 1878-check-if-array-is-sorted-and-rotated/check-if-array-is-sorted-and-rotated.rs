impl Solution {
    pub fn check(nums: Vec<i32>) -> bool {
        let n: usize = nums.len();
        (0..n).fold(0, |acc, i| { if nums[i] > nums[(i+1)%n] { acc+1 } else { acc } }) <= 1    
    }
}