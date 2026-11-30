class Solution:

    def palindrom(self, s: str, left:int, right: int) ->int:
        count = 0
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1
        return count

    def countSubstrings(self, s: str) -> int:
        count = 0
        for i in range(len(s)):
            count += self.palindrom(s, i, i) 
            count += self.palindrom(s, i, i+1)

        return count 

        