class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_by_value = {}
        for num in nums:
            if num in count_by_value:
                count_by_value[num] += 1
            else:
                count_by_value[num] = 1
        result = []
        i = 0
        while i < k:
            top_k_element = max(count_by_value, key = count_by_value.get )
            result.append(top_k_element)
            del count_by_value[top_k_element]
            i += 1
        return result