class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        for i in range(len(s)):
            pos = t.find(s[i])
            t=t[:pos]+t[pos+1:]
        if t=="":
            return True
        return False