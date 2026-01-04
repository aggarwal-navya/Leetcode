from math import sqrt
class Solution:
    def sumFourDivisors(self, nums: List[int]) -> int:
        ans=0
        for n in nums:
            divi=set()
            limit= int(sqrt(n))
            for i in range (1,limit+1):
                if n % i == 0:
                    divi.add(i)
                    divi.add(n//i)

                if len(divi) > 4:
                    break
            if len(divi) == 4:
                ans += sum(divi)
        return ans