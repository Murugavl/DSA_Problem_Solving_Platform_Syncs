class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        res = ""
        for i in words:
            res += i
            if res == s:
                return True
            if len(res) >= len(s):
                return False
        else:
            return False