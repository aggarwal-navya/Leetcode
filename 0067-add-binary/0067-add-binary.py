class Solution:
    def addBinary(self, a: str, b: str) -> str:
        x=int(a,2)
        y=int(b,2)
        total= x + y
        res= bin(total)[2:]
        return res
        