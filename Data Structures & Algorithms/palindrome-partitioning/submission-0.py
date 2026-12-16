class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []
        part = []

        def isPalindrome(l, r):
            while l < r:
                if s[l] != s[r]:
                    return False

                l += 1
                r -= 1

            return True

        def dfs(i):
            if i == len(s):
                result.append(part.copy())
                return

            for j in range(i, len(s)):
                if isPalindrome(i, j):
                    # Choose
                    part.append(s[i:j + 1])

                    # Explore
                    dfs(j + 1)

                    # Backtrack
                    part.pop()

        dfs(0)
        return result