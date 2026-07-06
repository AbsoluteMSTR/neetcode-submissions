class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        ptr = 0
        size = len(t)
        for char in s:
            if ptr < size and char == t[ptr]:
                ptr += 1
            
        return size - ptr
