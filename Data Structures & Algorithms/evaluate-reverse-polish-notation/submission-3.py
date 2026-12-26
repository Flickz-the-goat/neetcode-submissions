class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        op = {"*": "*", "/": "/", "-": "-", "+": "+"}

        for t in tokens:
            operation = op.get(t, -1)

            if operation == -1:
                num = int(t)
                stack.append(num)
            else:
                num2 = stack.pop()
                num1 = stack.pop()
                ans = 0

                match operation: 
                    case "*":
                        ans = num1 * num2
                    case "/":
                        ans = num1 // num2
                    case "+": 
                        ans = num1 + num2
                    case "-":
                        ans = num1 - num2
                print(ans)
                stack.append(ans)
        return stack.pop(0)
