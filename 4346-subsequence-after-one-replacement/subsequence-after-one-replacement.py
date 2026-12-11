class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        a, b = 0, 0
        m, n = len(s), len(t)

        for i in range(n):
            if b < m and s[b] == t[i]:
                b += 1
            if a < m:
                if s[a] == t[i]:
                    a += 1
                else:
                    b = max(b, a + 1)

        return a == m or b == m