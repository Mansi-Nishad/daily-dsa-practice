
from typing import List

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:

        from array import array

        # Step 1: Store prerequisites of each node
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        # Step 2: Initialize DP array
        size = 1 << n
        dp = array('i', [-1]) * size
        dp[0] = 0

        # Step 3: Check all possible subsets
        for mask in range(size):

            if dp[mask] == -1:
                continue

            # Calculate next position
            pos = mask.bit_count() + 1

            # Find unprocessed nodes
            remaining = (size - 1) ^ mask

            while remaining:

                bit = remaining & -remaining
                remaining ^= bit

                node = bit.bit_length() - 1

                # Check if all prerequisites are completed
                if (pre[node] & mask) == pre[node]:

                    new_mask = mask | bit

                    # Calculate maximum profit
                    profit = dp[mask] + score[node] * pos

                    dp[new_mask] = max(dp[new_mask], profit)

        # Return maximum possible profit
        return dp[size - 1]
