class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for chars in strs:
            length_chars = len(chars)
            encoded_string += str(length_chars) + '#' + chars
        return encoded_string

    def decode(self, s: str) -> List[str]:
        # [Hello, World]
        # We need a way to count up the length first, 
        res = []
        # 5#Hello5#World

        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j]) # this is where you add the 5
            i = j + 1 # 2 
            j = i + length # 7
            res.append(s[i:j])
            i = j
        return res 

 