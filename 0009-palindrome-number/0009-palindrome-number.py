class Solution:
    def isPalindrome(self, x: int) -> bool:
        result=0
        num=x
        while(num>0):
            n= num % 10
            result= result * 10 + n
            num= num//10
        return result == x