class Solution:
    def isStrobogrammatic(self, num: str) -> bool:
        t = []
        for d in num:
            if d in {'0','1','8'}: t.append(d)
            elif d == '2': t.append('5')
            elif d == '5': t.append('2')
            elif d == '6': t.append('9')
            elif d == '9': t.append('6')
            else: return False
        return num == ''.join(t[::-1])