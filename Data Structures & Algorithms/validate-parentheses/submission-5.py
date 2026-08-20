class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for c in s:

            if c == '(' or c == '{' or c == '[':
                stack.append(c)
                print("append")

            elif c == ')':
                if len(stack) == 0:
                    return False
                elif stack[-1] != '(':
                    print(stack[-1])
                    print("peek")
                    return False
                else:
                    stack.pop()
            elif c == '}':
                if len(stack) == 0:
                    return False
                elif stack[-1] != "{":
                    print(stack[-1])
                    # print(s[i])
                    print("peek")
                    
                    return False
                else:
                    stack.pop()
            elif c == "]":
                if len(stack) == 0:
                    return False
                elif stack[-1] != "[":
                    print(stack[-1])
                    print("peek")
                    return False
                else:
                    stack.pop()
            
        if len(stack) != 0:
            return False

        return True
        

        