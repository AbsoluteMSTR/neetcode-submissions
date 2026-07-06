class Solution:
    __slots__ = ("ptr", )

    def __init__(self):
        self.ptr = 0

    def appendCharacters(self, s: str, t: str) -> int:
        for char in s:
            if self.ptr < len(t) and char == t[self.ptr]:
                self.ptr += 1
            
        return len(t) - self.ptr
