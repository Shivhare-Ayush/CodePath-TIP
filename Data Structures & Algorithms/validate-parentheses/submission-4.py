'''
U - We are given a string of 6 posible letters. we must check if all opens pair with close return boolean 
M - hashmap, and stack
P - We will do one pass through the string, since we cant change the order of input, we push to a new stack. Then there are 6 possible combinations, so we can make a finite comination matrix using a hash map to lookup the pair we are checking for. 
I - 
I rem stacks can be implemented using the python list just with push pop operations. 
R - O(n) with a constant time hashmap 
E - We handle for early program exit, and all failure modes  
'''
class Solution:
    def isValid(self, s: str) -> bool:
        stack = [] 
        matrix = {
            '(':')', 
            '[':']',
            '{':'}'
        }
        # Key , expected Value 
        for char in s:
            if char in matrix.keys():
                print("appended", char)
                stack.append(char)
            else:
                if not stack or matrix[stack[-1]] != char:
                    return False
                stack.remove(stack[-1])
        
        return not stack 
