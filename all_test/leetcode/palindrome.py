class Solution:

    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        rst = 0
        while rst < x:
            temp = x % 10
            x = int(x / 10)
            rst = rst * 10 + temp
        if x == rst or x == int(rst / 10):
            return True
        else:
            return False


s = Solution()
s.isPalindrome(1331)