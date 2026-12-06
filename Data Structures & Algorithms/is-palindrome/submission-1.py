class Solution:
    def isPalindrome(self, s: str) -> bool:
        strs = ''
        for i in s:
            if i.isalnum():
                strs += i
        return strs.upper() == strs[::-1].upper()
        