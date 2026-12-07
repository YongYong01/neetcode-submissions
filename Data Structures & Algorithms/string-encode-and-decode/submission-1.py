class Solution:

    def encode(self, strs: List[str]) -> str:
        e_string = ""
        for word in strs:
            e_string += str(len(word)) + "#" + word
        return e_string

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            d_string = ""
            length = int(s[i:j])
            d_string = s[j + 1:j + 1 + length]
            result.append(d_string)
            i = j + 1 + length
        
        return result