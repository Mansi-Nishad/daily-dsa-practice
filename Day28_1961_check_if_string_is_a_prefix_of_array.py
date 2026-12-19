
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        # Initialize an empty string
        result = ""

        # Traverse each word in the array
        for word in words:

            # Concatenate the current word
            result += word

            # Check if result matches the given string
            if result == s:
                return True

            # If result becomes longer than s
            if len(result) > len(s):
                return False

        # Return False if no match is found
        return False
