class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        n= len(nums)
        count= [0] *n

        arr= [(nums[i], i) for i in range(n)]

        def merge(left, right):
            res=[]
            i,j=0,0
            n, m= len(left), len(right)
            while i <n and j<m :
                if left[i][0] <= right[j][0]:
                    count[left[i][1]] +=j
                    res.append(left[i])
                    i+=1
                else:
                    res.append(right[j])
                    j +=1
            while i<n:
                count[left[i][1]] +=j
                res.append(left[i])
                i+=1
            while j<m:
                res.append(right[j])
                j+=1
            return res
        def mergesort(nums):
            if len(nums) <=1:
                return nums
            mid= len(nums) //2
            left= mergesort(nums[:mid])
            right= mergesort(nums[mid:])

            return merge(left,right)

        mergesort(arr)
        return count