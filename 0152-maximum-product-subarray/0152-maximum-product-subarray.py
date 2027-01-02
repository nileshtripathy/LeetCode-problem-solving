class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        res = nums[0]
        cur_min = cur_max = nums[0]

        for n in nums[1:]:
            tmp_max = max(n, n * cur_max, n * cur_min)
            cur_min = min(n, n * cur_max, n * cur_min)
            cur_max = tmp_max

            res = max(res, cur_max)
        
        return res