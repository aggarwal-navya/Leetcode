class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count1=0
        ele1=0
        count2=0
        ele2=0
        for i in nums:
            if count1 == 0 and i != ele2:
                count1 =1
                ele1= i
            elif count2 ==0 and i !=ele1:
                count2 =1
                ele2= i
            elif ele1 == i:
                count1 +=1
            elif ele2 == i:
                count2 +=1
            else:
                count1 -=1
                count2 -=1
        res=[]
        n=len(nums)
        if nums.count(ele1) > n//3:
            res.append(ele1)
        if ele1 != ele2 and nums.count(ele2) > n//3:
            res.append(ele2)
        return res