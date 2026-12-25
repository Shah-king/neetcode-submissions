class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        tagger = {')', '(', ']', '[', '}', '{'}
        for i in stack:
            if i in "([{":
                stack.append(i)
            elif i in ")]}":
                stcak.append(i)
            return False
        return True