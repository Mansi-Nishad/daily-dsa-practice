
# Day 32 - LeetCode 2262
# Total Appeal of A String

class Solution:
    def appealSum(self, s: str) -> int:

        # Store the last occurrence of each character
        last = {}

        # Total appeal of all substrings
        total = 0

        # Appeal of substrings ending at current index
        current = 0

        # Traverse the string
        for i, ch in enumerate(s):

            # Calculate the contribution of current character
            current += i - last.get(ch, -1)

            # Add current appeal to the final answer
            total += current

            # Update the last occurrence
            last[ch] = i

        return total
