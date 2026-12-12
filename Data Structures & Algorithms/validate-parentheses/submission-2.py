class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        ref = {']':'[',')':'(','}':'{'}
        for i in s:
            if stack and ref.get(i) == stack[-1]:
                stack.pop(-1)
            else:
                stack.append(i)
        return stack == []