class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        hm = { id: value for id, value in nums1 }
        for id, value in nums2:
            if id in hm: hm[id] += value
            else: hm[id] = value
        return sorted([[id, value] for id, value in hm.items()])
