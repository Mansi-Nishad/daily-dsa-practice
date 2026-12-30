
from collections import Counter
from typing import List

class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:

        # Count frequency of each string
        freq = Counter(arr)

        # Traverse array in original order
        for s in arr:

            # Check if string appears only once
            if freq[s] == 1:
                k -= 1

                # Return kth distinct string
                if k == 0:
                    return s

        # Return empty string if not found
        return ""
