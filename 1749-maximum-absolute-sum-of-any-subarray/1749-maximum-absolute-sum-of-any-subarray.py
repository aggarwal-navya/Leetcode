class Solution:
    def maxAbsoluteSum(self, nums: List[int]) -> int:
        curmax=0
        maxsum= -inf
        curmin=0
        minsum= inf
        for i in nums:
            curmax+= i
            maxsum= max(maxsum, curmax)
            if curmax <0:
                curmax =0

            curmin+=i
            minsum= min(minsum, curmin)
            if curmin >0:
                curmin=0

        return max(maxsum, abs(minsum))