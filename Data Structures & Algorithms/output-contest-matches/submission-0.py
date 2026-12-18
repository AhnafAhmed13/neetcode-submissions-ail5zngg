class Solution:
    def findContestMatch(self, n: int) -> str:
        a = [i for i in range(1, n + 1)]
        while True:
            b = []
            l = 0; r = len(a) - 1
            while l < r:
                b.append((a[l], a[r]))
                l += 1; r -= 1
            if len(b) == 1: return str(b[0]).replace(" ", "")
            a = b[:]