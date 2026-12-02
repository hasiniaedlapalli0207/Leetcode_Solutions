class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        min_angle=minutes*6
        hours_angle=hour*30+minutes*0.5
        diff = abs(hours_angle-min_angle)
        other=360-diff
        return min(diff,other)