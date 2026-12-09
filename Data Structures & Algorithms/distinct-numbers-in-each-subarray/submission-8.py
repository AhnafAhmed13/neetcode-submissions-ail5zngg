class Solution:
    def distinctNumbers(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for i in range(k):
            n = nums[i]
            count[n] = 1 + count.get(n, 0)
        res = [len(count)]
        if len(nums) == k: return res
        for i in range(k, len(nums)):
            n = nums[i]
            left = nums[i - k]
            if left == n:
                res.append(res[-1])
                continue
            count[left] -= 1
            if count[left] == 0: del count[left]
            count[n] = 1 + count.get(n, 0)
            res.append(len(count))
        return res