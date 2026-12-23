class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1, 2, 4, 6]
        # how do i create [1, 1, 2, 8]
        # how do i create [48, 24, 6, 1]

        left_product, right_product = [], []
        current_left_product, current_right_product = 1, 1
        
        # Builds left product
        for num in nums: 
            left_product.append(current_left_product)
            current_left_product *= num
        
        # [1, 1, 2, 8]

        # Builds right product
        for i in range(len(nums) - 1, -1, -1):
            right_product.append(current_right_product)
            current_right_product *= nums[i]
        # [48,24,6,1]
        right_product.reverse()
        
        result = []

        for i in range(len(nums)):
            result.append(left_product[i] * right_product[i])
        
        return result
            