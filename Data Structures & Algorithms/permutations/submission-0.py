class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        permutation = []
        used = set()

        def dfs():
            if len(permutation) == len(nums):
                result.append(permutation.copy())
                return

            for num in nums:
                if num in used:
                    continue

                # Choose
                permutation.append(num)
                used.add(num)

                # Explore
                dfs()

                # Backtrack
                permutation.pop()
                used.remove(num)

        dfs()
        return result