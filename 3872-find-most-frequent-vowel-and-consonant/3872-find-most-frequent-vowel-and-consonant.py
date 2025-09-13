class Solution:
    def maxFreqSum(self, s: str) -> int:
        dv= dict()
        dc= dict()
        max_vowel, max_cons= 0,0
        for i in range(len(s)):
            ch= s[i]
            if ch in 'aeiou':
                if ch not in dv:
                    dv[ch] =1 
                else:
                    dv[ch] = dv[ch] +1
                if dv[ch] > max_vowel:
                    max_vowel= dv[ch]
            else:
                if ch not in dc:
                    dc[ch] =1
                else:
                    dc[ch]= dc[ch] +1
                if dc[ch] > max_cons:
                    max_cons= dc[ch]
        result= max_vowel + max_cons
        return result