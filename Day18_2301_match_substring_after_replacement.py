
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = set()

        for old, new in mappings:
            mp.add((old, new))

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            flag = True

            for j in range(m):
                if s[i + j] != sub[j] and (sub[j], s[i + j]) not in mp:
                    flag = False
                    break

            if flag:
                return True

        return False
