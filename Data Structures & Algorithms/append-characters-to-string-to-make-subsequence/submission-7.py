class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        pointer = 0
        size = len(t)
        for c in s:
            if pointer < size and c == t[pointer]:
                pointer += 1
            
        return size - pointer
