class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # [3, 4, 5, 6]
        index_by_value = {}
        
        for i in range(len(nums)):
            diff = target - nums[i] # 4
            if diff in index_by_value: 
                return [index_by_value[diff], i]
            else:
                index_by_value[nums[i]] = i