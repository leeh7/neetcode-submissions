class Solution:
    def isValid(self, s: str) -> bool:
        # create dict of closed to open bracket pairings
        # create stack array containing open brackets
        
        pairings = {']': '[', ')': '(', '}': '{'}
        brackets = []
        # loop through string per char
        # if open bracket, add to stack
        # if closed bracket, check pairs dict for matching closed bracket key
        # if corresponding value matches last value in stack, pop open bracket from stack
        
        for b in s:
            if b not in pairings:
                brackets.append(b)
                continue
            if len(brackets) == 0 or brackets[-1] != pairings[b]:
                return False
            else:
                brackets.pop()
   
        return len(brackets) == 0
        

        # after loop check if stack is empty, if empty return True and vice versa

        return len(brackets) == 0