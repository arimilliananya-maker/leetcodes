class Solution:
    def countPrefixes(self, words: list[str], s: str) -> int:
        count=0
        i=0
        for i in words:
            if len(i)<=len(s):
                if i==s[:len(i)]:
                    count+=1
        return count