class Solution:
    def reverse(self, x: int) -> int:
        p=0
        rev=0
        if(x<0):
            x=x*(-1)
            p=1
        while(x>0):
            d=x%10
            x=x//10
            rev=(rev*10)+d
        if rev < -2**31 or rev > 2**31 - 1:
            return 0
        if (p==1):
            rev=rev*(-1)
        return rev