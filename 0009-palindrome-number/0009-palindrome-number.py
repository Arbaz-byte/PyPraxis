class Solution:
    def isPalindrome(self, x: int) -> bool:

        x = str(x)
        return x == x[::-1]
        """
        # Negative Number and non-zero number can't be a palindrom 
        if x < 0 or (x !=0 and x % 10 == 0):
            return False
        
        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10

            # Comparing Half (handles even and odd)
        return x == reversed_half or x == reversed_half // 10 """


        