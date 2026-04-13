class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        major= -1
        vote=0
        for i in nums:
            if vote ==0:
                major =i
                vote+=1
            else:
                if major == i:
                    vote +=1
                else:
                    vote-=1
        return major