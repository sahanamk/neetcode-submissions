'''from collections import Counter'''
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''letters_s=dict()
        letters_t=dict()
        for i in s:
            if i not in letters_s.keys():
                letters_s[i]=1
            else:
                letters_s[i]+=1

        for i in t:
            if i not in letters_t.keys():
                letters_t[i]=1
            else:
                letters_t[i]+=1
        if letters_t == letters_s:
            return True
        return False'''
        
        '''return len(s)==len(t) and Counter(s)==Counter(t)'''

        if len(s)!=len(t):
            return False
        count=[0]*26

        for a,b in zip(s,t):
            count[ord(a)-ord('a')]+=1
            count[ord(b)-ord('a')]-=1

        return not any(count)

        
        