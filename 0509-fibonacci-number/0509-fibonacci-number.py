class Solution:
    def fib(self, n: int) -> int:
        if n == 0 or n == 1:
            return n
        f1=1
        f2=0
        for i in range (2, n+1):
            curr= f1 + f2
            f2 = f1
            f1 = curr
        return curr