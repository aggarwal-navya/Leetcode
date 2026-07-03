class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        cmax, cmin= 1,1
        res= nums[0]
        for n in nums:
            vals= (n,n * cmax, n*cmin)
            cmax,cmin= max(vals), min(vals)
            res= max(res, cmax)
        return res