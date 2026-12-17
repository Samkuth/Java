'''
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
'''

import operator
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        ops = {
            "+": operator.add, 
            "-": operator.sub, 
            "*": operator.mul, 
            "/": lambda a,b: int(a/b)}
        
        result = 0
        arth = []

        for op in tokens:
            if op not in ops:
                arth.append(int(op))

            else:
                a = arth.pop()
                b = arth.pop()
                result = ops[op](b, a)
                arth.append(result)

        return arth[-1]