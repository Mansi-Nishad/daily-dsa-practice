
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:

        # Get the length of the input array
        n = len(nums)

        # Calculate differences between consecutive elements
        diff = [nums[i + 1] - nums[i] for i in range(n - 1)]

        # Store consecutive equal differences from left
        left = [1] * (n - 1)

        # Store consecutive equal differences from right
        right = [1] * (n - 1)

        # Build the left array
        for i in range(1, n - 1):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        # Build the right array
        for i in range(n - 3, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        # Find the longest sequence without modification
        base = max(left) + 1
        ans = min(n, base + 1)

        # Try changing each middle element
        for i in range(1, n - 1):

            # Calculate the required common difference
            total = nums[i + 1] - nums[i - 1]

            # Replacement must be an integer
            if total % 2 != 0:
                continue

            d = total // 2

            l = 0
            r = 0

            # Check matching differences on the left
            if i >= 2 and diff[i - 2] == d:
                l = left[i - 2]

            # Check matching differences on the right
            if i + 1 < n - 1 and diff[i + 1] == d:
                r = right[i + 1]

            # Update the maximum sequence length
            ans = max(ans, l + r + 3)

        # Return the maximum possible length
        return ans
