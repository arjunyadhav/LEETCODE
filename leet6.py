#ZIG ZAG CONVERSIONs
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        n=numRows
        if n==1:
            return s
        res=""
        for i in range(n):
            inc=(n-1)*2
            for j in range(i,len(s),inc):
                res+=s[j]
                if (i>0)and(i<n-1 and j+inc-2*i<len(s)):
                    res+=s[j+inc-2*i]
        return res

        
            

            
