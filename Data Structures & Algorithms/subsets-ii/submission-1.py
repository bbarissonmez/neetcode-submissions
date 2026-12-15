class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)
        nums.sort()

        def dfs(subset, index):
            if index >= n:
                res.append(subset.copy())
                return

            subset.append(nums[index])
            dfs(subset, index+1)
            subset.pop()

            while index + 1 < n and (nums[index] == nums[index+1]):
                index += 1

            dfs(subset, index+1)

        dfs([], 0)
        return res