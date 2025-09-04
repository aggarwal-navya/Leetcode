class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        freq_map=dict()
        for i in range(0,len(nums)):
            if nums[i] not in freq_map:
                freq_map[nums[i]] = 1
            else:
                freq_map[nums[i]] += 1
        for key in freq_map:
            if freq_map[key] == 1:
                return key 