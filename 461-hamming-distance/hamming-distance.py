class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        s=x^y
        st=str(bin(s)[2:])
        r=st.count("1")
        return(r)

