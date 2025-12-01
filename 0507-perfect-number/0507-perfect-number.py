class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num == 1:
            return False
        total =1
        i=2
        while i*i <= num:
            if num % i == 0:
                pair= num // i
                total += i
                if pair != i:
                    total += pair
            i +=1
        return total == num 