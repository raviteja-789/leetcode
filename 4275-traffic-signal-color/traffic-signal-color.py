class Solution:
    def trafficSignal(self, timer: int) -> str:
        t=timer
        if t==0:
            return("Green")
        elif t==30:
            return("Orange")
        elif t>30 and t<=90:
            return("Red")
        else:
            return("Invalid")
        