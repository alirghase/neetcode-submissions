class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count_by_value = {}
        for num in nums:
            if num in count_by_value:
                count_by_value[num] += 1
            else:
                count_by_value[num] = 1
        buckets = []
        
        # create bucket
        for _ in range(len(nums) + 1):
            buckets.append([])
        
        # prepopulate the bucket
        for num, frequency in count_by_value.items():
            buckets[frequency].append(num)

        result = []
        # Collect the top k most frequent numbers
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                result.append(num)
            
            if len(result) == k:
                return result
