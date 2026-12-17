class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        res = []

        def backtrack(index, word, substring):
            if index >= n :
                if not word:
                    res.append(substring.copy())
                return

            char = s[index]
            word += char

            # Cut the palindrome here, move on
            if self.isPalindrome(word):
                substring.append(word)
                backtrack(index+1, "", substring)
                substring.pop()

            # Keep extending the palindrome
            backtrack(index+1, word, substring)
            

        backtrack(0, "", [])
        return res

    def isPalindrome(self, s):
        n = len(s)
        for i in range (n // 2):
            if s[i] != s[n-i-1]:
                return False

        return True


        