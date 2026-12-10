
class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:

        mp = {}

        for old, new in operations:
            mp[old] = new

        for i in range(len(nums)):
            path = []
            x = nums[i]

            while x in mp:
                path.append(x)
                x = mp[x]

            for val in path:
                mp[val] = x

            nums[i] = x

        return nums
