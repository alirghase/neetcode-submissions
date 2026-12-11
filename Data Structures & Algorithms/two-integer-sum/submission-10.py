class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        two_sum = {}
        for i, num in enumerate(nums):
            difference = target - num
            if difference in two_sum:
                min_index = min(two_sum[difference], i)
                max_index = max(two_sum[difference], i) 
                if min_index != max_index:  
                    return [min_index, max_index]
            else:
                two_sum[num] = i
