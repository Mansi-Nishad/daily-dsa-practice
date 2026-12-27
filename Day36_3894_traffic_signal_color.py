
# Day 36 - LeetCode 3894
# Problem: Traffic Signal Color

class Solution:
    def trafficSignal(self, timer: int) -> str:

        # Check if timer is 0
        if timer == 0:
            return "Green"

        # Check if timer is exactly 30
        elif timer == 30:
            return "Orange"

        # Check if timer is between 30 and 90
        elif 30 < timer <= 90:
            return "Red"

        # If no condition matches
        else:
            return "Invalid"
