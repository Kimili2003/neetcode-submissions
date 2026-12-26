class Solution:

    def isAct (self, token: str) -> bool:
        if token == '+' or token == '-' or token == '*' or token == '/':
            return True
        else:
            return False

    def evalRPN(self, tokens: List[str]) -> int:
        myStack = []
        for token in tokens:
            if not self.isAct(token):
                myStack.append(int(token))
            else:
                b = myStack.pop()
                a = myStack.pop()
                if token == '+':
                    myStack.append(int(a + b))
                elif token == '-':
                    myStack.append(int(a - b))
                elif token == '*':
                    myStack.append(int(a * b))
                elif token == '/':
                    myStack.append(int(a / b))
        
        return myStack.pop()

