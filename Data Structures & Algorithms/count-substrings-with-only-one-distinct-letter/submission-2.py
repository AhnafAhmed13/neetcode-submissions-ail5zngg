class Solution:
    def countLetters(self, s: str) -> int:
        def sum(n): return n * (n + 1) // 2
        res = 0
        l = 0; r = 1
        while r < len(s):
            if s[l] != s[r]:
                res += sum(r - l)
                l = r
            # print(l, r, s[l], s[r], res)
            r += 1
        res += sum(r - l)
        return res