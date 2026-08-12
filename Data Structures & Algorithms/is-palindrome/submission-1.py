class Solution:
    def isPalindrome(self, s: str) -> bool:
        filtered_s = ""
        for char in s:
            if ord('a') <= ord(char) <= ord('z') or ord('A') <= ord(char) <= ord('Z') or ord('0') <= ord(char) <= ord('9'):
                    filtered_s += char.lower()

        first_char = 0
        last_char = len(filtered_s) - 1

        validity = True
        while first_char <= last_char:
            if filtered_s[first_char] != filtered_s[last_char]:
                validity = False
                break
            first_char += 1
            last_char -= 1

        print(filtered_s)
        return validity
