class Solution:
    def repeatedNTimes(self, nums: List[int]) -> int:
        dict={}
        for i in nums:
            if i in dict:
                return i
            dict[i] = 1