class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        num=0
        for i in digits:
            num = num *10 +i
        num += 1
        new_digits= []
        while num >0:
            n = num % 10
            new_digits.insert(0,n)
            num = num//10
        return new_digits