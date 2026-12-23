class Solution:
    def isValid(self, s: str) -> bool:
        # create dict of closed to open bracket pairings
        # create stack array containing open brackets

        if len(s) < 2: return False
        
        pairings = {']': '[', ')': '(', '}': '{'}
        stack = []

        # loop through string per char
        # if open bracket, add to stack
        # if closed bracket, check pairs dict for matching closed bracket key
        # if corresponding value matches last value in stack, pop open bracket from stack

        # For every bracket in the expression.
        for char in s:

            # If the character is an closing bracket
            if char in pairings:

                # Pop the topmost element from the stack, if it is non empty
                # Otherwise assign a dummy value of '#' to the top_element variable
                top_element = stack.pop() if stack else None

                # The mapping for the opening bracket in our hash and the top
                # element of the stack don't match, return False
                if pairings[char] != top_element:
                    return False
            else:
                # We have an opening bracket, simply push it onto the stack.
                stack.append(char)

        # In the end, if the stack is empty, then we have a valid expression.
        # The stack won't be empty for cases like ((()
        return not stack