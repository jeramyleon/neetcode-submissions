class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        result = []
        subset = []

        def dfs(i):
            if i == len(nums):
                result.append(subset.copy())
                return

            # Include the current element
            subset.append(nums[i])
            dfs(i + 1)

            # Backtrack
            subset.pop()

            # Skip duplicates
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1

            # Exclude the current element
            dfs(i + 1)

        dfs(0)
        return result