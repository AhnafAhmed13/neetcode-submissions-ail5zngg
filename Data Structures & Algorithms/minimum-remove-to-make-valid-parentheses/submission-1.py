class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        s = list(s)
        curr = 0
        for i in range(len(s)):
            c = s[i]
            if c != "(" and c != ")": continue
            if c == ")":
                if curr == 0: s[i] = ''
                else: curr -= 1
            else: curr += 1
        i = len(s) - 1
        while curr > 0 and i >= 0:
            c = s[i]
            if c == "(":
                s[i] = ''
                curr -= 1
            i -= 1
        return ''.join(s)
        
            