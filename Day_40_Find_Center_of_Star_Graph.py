
from typing import List

class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:

        # Check which node is common in first two edges
        if edges[0][0] in edges[1]:
            return edges[0][0]
        else:
            return edges[0][1]
