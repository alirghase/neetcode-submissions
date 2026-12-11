class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pairs = sorted((num, i) for i, num in enumerate(nums))
        l_ptr = 0
        r_ptr = len(nums) - 1
        while l_ptr < r_ptr:
            if (pairs[l_ptr][0] + pairs[r_ptr][0]) > target:
                r_ptr -= 1
            elif (pairs[l_ptr][0] + pairs[r_ptr][0]) < target:
                l_ptr += 1
            else:
                min_index = min(pairs[l_ptr][1], pairs[r_ptr][1])
                max_index = max(pairs[l_ptr][1], pairs[r_ptr][1])
                return [min_index, max_index]