class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        tagger = {")": "(", "]": "[", "}": "{"}
        for i in stack:
            if s not in tagger:
                stack.append(i)
                continue
            if not stack or stack[-1] != tagger[i]:
                return False
            stack.pop()
        return not stack