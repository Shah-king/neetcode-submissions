class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        tagger = {')', '(', ']', '[', '}', '{'}
        for i in stack:
            if i not in "([{":
                stack.append(i)
            elif i in ")]}":
                if stack and stack[-1] == tagger[i]:
                    return True
                else:
                    return False
        return True