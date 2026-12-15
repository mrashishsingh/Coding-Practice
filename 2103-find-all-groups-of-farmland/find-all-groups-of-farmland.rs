impl Solution {
    pub fn find_farmland(land: Vec<Vec<i32>>) -> Vec<Vec<i32>> {
        let n = land.len();
        let m = land[0].len();

        let mut result = vec![];

        for top in 0..n {
            for left in 0..m {
                if land[top][left] == 1
                    && (top == 0 || land[top - 1][left] == 0)
                    && (left == 0 || land[top][left - 1] == 0)
                {
                    let (mut bottom, mut right) = (top, left);
                    while bottom < n - 1 && land[bottom + 1][left] == 1 {
                        bottom += 1;
                    }
                    while right < m - 1 && land[top][right + 1] == 1 {
                        right += 1;
                    }
                    result.push(vec![top as i32, left as i32, bottom as i32, right as i32]);
                }
            }
        }

        result
    }
}