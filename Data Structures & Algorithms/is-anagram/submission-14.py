class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        t_sorted = sorted(t)
        s_sorted = sorted(s)
        return t_sorted == s_sorted
