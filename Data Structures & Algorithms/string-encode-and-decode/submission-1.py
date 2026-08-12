class Solution:

    def encode(self, strs: List[str]) -> str:
        final_str = ""
        delimiter = "A "

        for string in strs:
            for char in string:
                final_str += str(ord(char)) + " "
            final_str += delimiter
        
        print(final_str)
        return final_str

    def decode(self, s: str) -> List[str]:

        strings = s.split()
        print(strings)

        substrings = [""]
        counter = 0

        for char in strings:
            if char == "A":
                substrings.append("")
                counter += 1
            else:
                substrings[counter] += chr(int(char))
        
        substrings = substrings[0 : len(substrings)-1]
        return substrings[0:len(substrings)]
