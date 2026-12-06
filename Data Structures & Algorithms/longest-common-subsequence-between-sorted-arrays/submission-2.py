class Solution:
    def longestCommonSubsequence(self, arrays: List[List[int]]) -> List[int]:
        res = []
        s = [set(a) for a in arrays]
        # find min
        for mn in arrays[0]:
            for a in s:
                if mn not in a:
                    break
            else:
                res.append(mn)
        if len(res) == 2 and res[0] == res[1]: return res[:1]
        return res