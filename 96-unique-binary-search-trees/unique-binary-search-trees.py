class Solution:
    def numTrees(self, n: int) -> int:
        x=2*n
        y=n+1
        z=n
        pro=1
        var1=0
        var2=0
        var3=0
        for i in range(1,x+1):
            pro=pro*i
            if(i==n):
                var3=pro
            if(i==y):
                var2=pro
            if(i==x):
                var1=pro           
        return var1//(var2*var3)