from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:

        # Step 1: Count the frequency of each character
        freq = Counter(s)

        # Step 2: Check if distinct characters are already <= k
        if len(freq) <= k:
            return 0

        # Step 3: Sort frequencies in ascending order
        frequencies = sorted(freq.values())

        # Step 4: Calculate how many distinct characters to remove
        remove = len(freq) - k

        # Step 5: Remove characters with minimum frequencies
        deletions = sum(frequencies[:remove])

        # Step 6: Return minimum number of deletions
        return deletions
