class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        l=nums[::-1]
        ans=nums+l
        return ans
        