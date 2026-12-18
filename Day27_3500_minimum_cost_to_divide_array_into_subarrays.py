
from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:

        n = len(nums)

        # Calculate prefix sums
        P = [0] * (n + 1)
        C = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        INF = float('inf')

        # DP for previous number of subarrays
        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for j in range(1, n + 1):

            curr = [INF] * (n + 1)
            hull = []
            head = 0

            for i in range(j, n + 1):

                p = i - 1

                # Add a new line
                if prev[p] != INF:

                    m = -C[p]
                    b = prev[p]

                    while len(hull) - head >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]

                        if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                            hull.pop()
                        else:
                            break

                    hull.append((m, b))

                x = P[i] + k * j

                # Query minimum value
                while len(hull) - head >= 2:

                    m1, b1 = hull[head]
                    m2, b2 = hull[head + 1]

                    if m1 * x + b1 >= m2 * x + b2:
                        head += 1
                    else:
                        break

                if head < len(hull):

                    m, b = hull[head]

                    curr[i] = x * C[i] + m * x + b

            # Check minimum cost for all possible divisions
            ans = min(ans, curr[n])

            prev = curr

        return ans
