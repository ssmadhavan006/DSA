class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)

        max_product = nums[0]
        current_max = nums[0]
        current_min = nums[0]

        for i in range(1,n):
            current_value=nums[i]
            previous_max = current_max
            previous_min = current_min
            current_max=max(current_value, previous_max*current_value, previous_min*current_value)
            current_min=min(current_value, previous_max*current_value, previous_min*current_value)
            max_product=max(max_product,current_max)
        return max_product
                