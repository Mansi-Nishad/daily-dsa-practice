
class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for ch in s:
            if stack and (
                abs(ord(stack[-1]) - ord(ch)) == 1
                or {stack[-1], ch} == {'a', 'z'}
            ):
                stack.pop()
            else:
                stack.append(ch)

        return ''.join(stack)
