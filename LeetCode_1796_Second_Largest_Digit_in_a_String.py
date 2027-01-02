
class Solution:
    def secondHighest(self, s: str) -> int:
        # Store unique digits
        digits = set()

        # Extract digits from the string
        for ch in s:
            if ch.isdigit():
                digits.add(int(ch))

        # Sort digits in descending order
        nums = sorted(digits, reverse=True)

        # Check if second largest digit exists
        if len(nums) < 2:
            return -1

        # Return second largest digit
        return nums[1]
