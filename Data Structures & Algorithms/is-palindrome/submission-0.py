class Solution:
    def isPalindrome(self, s: str) -> bool:
        filtered: List[str] = []
        for c in s:
            if c.isalnum():
                filtered.append(c.lower())
        
        joined = "".join(filtered)
        if joined == joined[::-1]:
            return True
        else:
            return False

