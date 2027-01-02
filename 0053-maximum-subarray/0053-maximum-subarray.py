class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_sum = nums[0]
        max_sum = nums[0]

        for x in nums[1:]:
            current_sum = max(x, current_sum + x)
            if current_sum > max_sum:
                max_sum = current_sum
        
        return max_sum