class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        diff = [0] * (n + 1)

        # Calculate coverage of existing bulbs
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        # Mark illuminated positions
        covered = [False] * n
        count = 0

        for i in range(n):
            count += diff[i]
            if count > 0:
                covered[i] = True

        # Install additional bulbs
        ans = 0

        for i in range(n):
            if not covered[i]:
                ans += 1

                pos = min(i + 1, n - 1)

                # Illuminate nearby positions
                for j in range(max(0, pos - 1),
                               min(n - 1, pos + 1) + 1):
                    covered[j] = True

        return ans
