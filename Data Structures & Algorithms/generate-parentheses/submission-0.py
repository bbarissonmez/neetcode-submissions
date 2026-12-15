class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = [] 
        bank = {"(": n, ")":n}

        def backtrack (chars):
            nonlocal res, bank

            if bank["("] == 0 and bank[")"] == 0:
                res.append(chars)
                return    
            
            if bank[")"] > 0 and bank["("] < bank[")"]:
                chars += ")"
                bank[")"] -= 1
                backtrack(chars)

                chars = chars[:-1]
                bank[")"] += 1
            
            if bank["("] > 0:
                chars += "("
                bank["("] -= 1
                backtrack(chars)

                chars = chars[:-1]
                bank["("] += 1
            



        backtrack("")
        return res
                