class Solution:
    def confusingNumber(self, n: int) -> bool:
        n = str(n); m = []
        for d in n:
            if d in {"2","3","4","5","7"}: return False
            elif d == "6": m.append("9")
            elif d == "9": m.append("6")
            else: m.append(d)
        return int(n) != int("".join(m[::-1]))