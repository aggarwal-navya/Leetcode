class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge_array(left, right):
    
            res=[]
            i,j=0,0
            n,m=len(left), len(right)
            while i<n and j<m:
                if left [i]<=right[j]:
                    res.append(left[i])
                    i +=1
                else:
                    res.append(right[j])
                    j+=1
            while i <n:
                res.append(left[i])
                i+=1
            while j<m:
                res.append(right[j])
                j+=1
            return res
        def merge_sort(nums):
            if len(nums) <=1:
                return nums
            mid= len(nums) //2
            left = merge_sort (nums[:mid])
            right= merge_sort(nums[mid:])
            return merge_array(left,right)
        return merge_sort(nums)