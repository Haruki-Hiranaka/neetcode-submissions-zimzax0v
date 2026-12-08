class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict: Dict[str, int] = {}
        t_dict: Dict[str, int] = {}

        if len(s) == len(t):
            for i in range(len(s)):
                s_dict[s[i]] = s_dict.get(s[i], 0) + 1
                t_dict[t[i]] = t_dict.get(t[i], 0) + 1
            if s_dict == t_dict:
                return True
            else:
                return False
        else:
            return False