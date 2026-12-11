class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        n = len(candidates)

        def dfs(index, curr_sum, total):
            if total == target:
                res.append(curr_sum)
                return

            if index >= n or total > target:
                return

            # Include current element
            dfs(index + 1,
                curr_sum + [candidates[index]],
                total + candidates[index])

            # Skip duplicates before excluding
            while index + 1 < n and candidates[index] == candidates[index + 1]:
                index += 1

            # Exclude current element
            dfs(index + 1, curr_sum, total)

        dfs(0, [], 0)
        return res