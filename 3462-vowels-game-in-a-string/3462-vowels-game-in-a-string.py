class Solution:
    def doesAliceWin(self, s: str) -> bool:
        count=0
        for i in range (len(s)):
            if s[i] in 'aeiou':
                count +=1

        return count > 0