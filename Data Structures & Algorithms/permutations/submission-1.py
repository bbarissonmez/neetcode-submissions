class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(index, curr):
            if index >= len(nums):
                res.append(curr.copy())
                return

            for num in nums:
                if num in curr:
                    continue
                curr.append(num)
                dfs(index + 1, curr)
                curr.pop()

        dfs(0, [])

        return res

        