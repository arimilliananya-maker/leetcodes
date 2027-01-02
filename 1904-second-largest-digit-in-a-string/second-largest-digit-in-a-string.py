class Solution:
    def secondHighest(self, s: str) -> int:
        nu='1234567890'
        su=sorted(set(s))
        ans=""
        for i in su:
            if i in nu:
                ans+=i 
        lst=list(ans)
        if len(lst)>=2:
            return int(lst[-2])
        return -1

