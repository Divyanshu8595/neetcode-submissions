class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        d = sorted(s)
        e = sorted(t)
        if d == e:
            return True
        else:
            return False
