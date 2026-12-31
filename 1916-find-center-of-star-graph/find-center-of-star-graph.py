class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        firstnode = edges[0]
        f1 = firstnode[0]
        f2 = firstnode[1]

        secondnode = edges[1]
        s1 = secondnode[0]
        s2 = secondnode[1]

        if f1 == s1 or f1 == s2:
            return f1
        
        return f2