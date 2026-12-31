class Solution:
    def arrangeCoins(self, n: int) -> int:
        c=0
        for i in range(1,n+1):
            if n-i>=0:
                n-=i
            else:
                break
            c+=1
        return c
        