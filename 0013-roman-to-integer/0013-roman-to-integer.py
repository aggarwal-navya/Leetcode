class Solution:
    def romanToInt(self, s: str) -> int:
        value={ "I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        pre=0
        total=0
        for i in reversed(s):
            current = value[i]
            if current < pre:
                total -= current
            else:
                total += current
                pre = current
        return total
        