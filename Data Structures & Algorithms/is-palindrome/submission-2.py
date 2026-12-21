class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Approach: use two pointers to traverse the string 
        # forwards and backwards at the same time, returning
        # false if they ever disagree.

        # FIRST: Strip the string of all non alphanumeric chars
        s = ''.join(ch.lower() for ch in s if ch.isalnum())

        # Dual traversal: harmless to traverse entire string
        for i in range(len(s)):
            if s[i] != s[len(s)-i-1]:
                return False
        return True

        # O(n) time complexity and O(1) space because the algorithm
        # only requires a simple iteration through s of len n