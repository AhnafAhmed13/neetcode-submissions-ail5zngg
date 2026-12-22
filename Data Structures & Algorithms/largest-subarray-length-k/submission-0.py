class Solution:
    def largestSubarray(self, nums: List[int], k: int) -> List[int]:
        res = nums[:k]
        for i in range(1, len(nums) - k + 1):
            for j in range(k):
                if nums[i + j] < res[j]:
                    break
                res = nums[i:i+k]
                break
        return res
