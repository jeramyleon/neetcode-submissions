class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        stack = []

        def dfs(openN, closedN):
            if openN == closedN == n:
                result.append("".join(stack))
                return

            # Add an opening parenthesis
            if openN < n:
                stack.append("(")
                dfs(openN + 1, closedN)
                stack.pop()

            # Add a closing parenthesis
            if closedN < openN:
                stack.append(")")
                dfs(openN, closedN + 1)
                stack.pop()

        dfs(0, 0)
        return result