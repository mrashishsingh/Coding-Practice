class Solution:
    def resultingString(self, s: str) -> str:
        def check(a, b):
            diff = abs(ord(a) - ord(b))
            return diff == 1 or diff == 25

        stack = []
        for ch in s:
            if stack and check(stack[-1], ch):
                stack.pop()
            else:
                stack.append(ch)
        return "".join(stack)