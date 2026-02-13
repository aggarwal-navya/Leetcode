class Solution:
    def reverse(self, x: int) -> int:
        result=0
        sign= -1 if x <0 else 1
        x *= sign
        INT_MAX = 2**31 - 1
        while x > 0:
            a = x % 10
            if result > INT_MAX // 10 or (result == INT_MAX // 10 and a > 7):
                return 0

            result = result * 10 + a
            x //= 10

        return sign * result