class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        clean=""
        for i in s:
            if i.isalnum():
                clean += i
        return clean == clean[::-1]