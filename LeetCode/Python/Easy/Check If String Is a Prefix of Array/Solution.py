class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        for i in s:
            if i == words[0]:
                return True
        else:
            return False