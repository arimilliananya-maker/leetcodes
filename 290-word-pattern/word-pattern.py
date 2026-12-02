class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        d={}
        s=s.split()
        if len(pattern)!=len(s):
            return False
        for ch,word in zip(pattern,s):
            if ch in d:
                if d[ch]!=word:
                    return False
            else:
                if word in d.values():
                    return False
                d[ch]=word
        return True