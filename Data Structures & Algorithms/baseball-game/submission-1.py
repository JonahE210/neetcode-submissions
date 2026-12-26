class Solution:
    def calPoints(self, operations: List[str]) -> int:

        res = []
        for operator in operations:

            if operator == '+':
                num_one = res[-2]
                num_two = res[-1]
                res.append(num_one + num_two)
            elif operator == 'D':
                temp = res[-1]
                res.append(temp * 2)

            elif operator == 'C':
                res.pop()

            if operator not in ('+', 'C', 'D'):
                res.append(int(operator))

        return sum(res)
