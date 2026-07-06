class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        size = len(t)
        ptr = 0
        for char in s:
            if ptr < size and char == t[ptr]:
                ptr += 1
            
        return size - ptr
