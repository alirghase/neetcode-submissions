class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        two_sum = {}
        for i in range(len(nums)):
            two_sum[nums[i]] = i
        for i in range(len(nums)):
            difference = target - nums[i]
            if difference in two_sum:
                min_index = min(two_sum[difference], i)
                max_index = max(two_sum[difference], i) 
                if min_index != max_index:  
                    return [min_index, max_index]
                else:
                    continue

                # [1, 3, 4, 2]
                # target = 6
                # 6 - 3 = 3