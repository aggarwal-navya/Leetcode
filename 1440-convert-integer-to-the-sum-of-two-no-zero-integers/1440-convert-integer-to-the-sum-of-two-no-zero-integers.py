class Solution:
    def getNoZeroIntegers(self, n: int) -> List[int]:
        a= n//2
        b= n-a
        while True:
            if '0' not in str(a) and '0' not in str(b):
                return [a,b]
            a +=1
            b -=1