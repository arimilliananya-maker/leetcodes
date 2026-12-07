class Solution:
    def longestPalindrome(self, s: str) -> int:
        d={}
        count=0
        for i in s:
            if i in d.keys():
                d[i]+=1
            else:
                d[i]=1
        odd=False
        for i in d.values():
            if i%2==0:
                count+=i
            else:
                count+=i-1 
                odd=True
        if odd:
            count+=1
        return count
        