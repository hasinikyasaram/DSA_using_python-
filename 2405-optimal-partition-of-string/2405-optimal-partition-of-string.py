class Solution:
    def partitionString(self, s: str) -> int:
        seen = set()
        parts = 1

        for char in s:
            if char in seen:
                parts += 1
                seen.clear()

            seen.add(char)

        return parts