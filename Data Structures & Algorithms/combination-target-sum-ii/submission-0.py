class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        result = []
        combination = []

        def dfs(i, total):
            if total == target:
                result.append(combination.copy())
                return

            if i >= len(candidates) or total > target:
                return

            # Include the current number
            combination.append(candidates[i])
            dfs(i + 1, total + candidates[i])

            # Backtrack
            combination.pop()

            # Skip duplicates
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1

            # Exclude the current number
            dfs(i + 1, total)

        dfs(0, 0)
        return result