class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        ans = curr = 0

        for i, c in enumerate(s):
            curr += i - last.get(c, -1)
            last[c] = i
            ans += curr

        return ans