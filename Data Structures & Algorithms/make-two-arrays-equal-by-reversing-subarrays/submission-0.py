from collections import Counter
class Solution:
    def canBeEqual(self, target: List[int], arr: List[int]) -> bool:
        t = Counter(target)
        a = Counter(arr)
        if len(t) != len(a): return False
        for k in t:
            if k not in a: return False
            if t[k] != a[k]: return False
        return True
