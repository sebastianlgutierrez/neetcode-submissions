class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Edge: If the strings lengths don't agree, return False
        if (len(s) != len(t)):
            return False
        s_dict = {}
        t_dict = {}
        str_len = len(s)
        # Otherwise, for every char in string s & t
        # we count # of occurences in distinct dictionaries
        for i in range(str_len):
            # for string s
            if s_dict.get(s[i]) is None:
                s_dict[s[i]] = 1
            else:
                s_dict[s[i]] = s_dict[s[i]] + 1
            # and for string t
            if t_dict.get(t[i]) is None:
                t_dict[t[i]] = 1
            else:
                t_dict[t[i]] = t_dict[t[i]] + 1
        # Next, we compare the dictionaries:
        # If characters and # of occurences line up, 
        # the strings are valid anagrams.
        if s_dict == t_dict:
            return True
        return False
