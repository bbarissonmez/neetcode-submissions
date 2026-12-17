class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        mapping = dict(zip("23456789",["abc","def","ghi","jkl","mno","pqrs","tuv","wxyz"]))

        res = []

        def backtracking(index, combination):
            if index == len(digits):
                res.append(combination)
                return
            
            digit = digits[index]

            for potential_char in mapping[digit]:
                combination += potential_char
                backtracking(index+1, combination)
                combination = combination[:-1]

        backtracking(0, "")
        return res
        