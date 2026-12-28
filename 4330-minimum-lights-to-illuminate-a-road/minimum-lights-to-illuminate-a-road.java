class Solution {
    public int minLights(int[] lights) {
        int m = lights.length;
        int[] diff = new int[m + 1];

        for (int i = 0; i < m; i++) {
            int f = lights[i];

            if (f > 0) {
                int a = Math.max(0, i - f);
                int b = Math.min(m - 1, i + f);

                diff[a] += 1; diff[b + 1] -= 1;
            }
        } 

        int cnt = 0;
        int run = 0, lcCnt = 0;
        for (int i = 0; i < m; i++) {
            run += diff[i];

            if (run == 0) lcCnt++;
            else {
                cnt += (lcCnt + 3 - 1) / 3;
                lcCnt = 0;
            }
        } 

        return cnt + ((lcCnt + 3 - 1) / 3);
    }
}