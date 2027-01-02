class Solution:
    def secondHighest(self, s: str) -> int:
        x=set()
        for i in s:
            if(i.isdigit()):
                x.add(i)
        x=sorted(x)
        if(len(x)<=1):
            return -1
        return int(x[-2])