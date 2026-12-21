class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Approach: use two pointers to traverse the string 
        # forwards and backwards at the same time, returning
        # false if they ever disagree.

        # FIRST: Strip the string of all non alphanumeric chars,
        # convert to lowercase
        s = ''.join(ch.lower() for ch in s if ch.isalnum())

        # Dual traversal: terminate at half string
        for i in range(len(s)):
            if i == len(s)-i-1:
                return True
            if s[i] != s[len(s)-i-1]:
                return False
        return True

        # O(n/2) time complexity and O(1) space