class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = set()
        n = len(nums)

        def dfs(subset, index):
            if index >= n:
                res.add(subset)
                return

            dfs(subset, index+1)
            subset += (nums[index],)
            dfs(subset, index+1)

        dfs((), 0)
        return [list(s) for s in res]       