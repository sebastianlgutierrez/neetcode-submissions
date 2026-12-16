class Solution:

    def encode(self, strs: List[str]) -> str:
        # Possible approaches: 
        # encode by inserting a string's length before it
        # we know strings are between 0 and 200 chars long
        # so let's allocate 3 chars at the start of each encoding for length
        encoded_strs = ""
        for s in strs: 
            # Extract string length and count the number of zeros it must
            # be prefaced with in the string (considering max length is 200,
            # a three digit number at most)
            s_len = len(s)
            pre_zeros = 3
            while s_len != 0:
                pre_zeros -= 1
                # Using integer division to truncate -> 0
                s_len //= 10
            # Append preceding zeros, the length, and the string to the
            # encoded string
            for _ in range(pre_zeros): encoded_strs += '0'
            if pre_zeros < 3: encoded_strs += str(len(s))
            encoded_strs += s
        return encoded_strs

    def decode(self, s: str) -> List[str]:
        # Result List of Strings
        strs = []
        # Using flags
        reading_len = True; reading_str = False
        curr_len = ''; str_len = 0; curr_str = ''
        # This way we don't have to worry about out of bounds access
        for i in range(len(s)):
            if reading_len == True:
                curr_len += s[i]
                if len(curr_len) == 3:
                    str_len = int(curr_len)
                    curr_len = ''
                    # Handle cases where the string is 0 chars long
                    if str_len == 0: 
                        strs.append("")
                        # Do not reset reading len, reading str flags
                        continue
                    reading_len = False
                    reading_str = True
            elif reading_str == True:
                curr_str += s[i]
                if len(curr_str) == str_len:
                    reading_len = True
                    reading_str = False
                    strs.append(curr_str)
                    str_len = 0
                    curr_str = ''
        return strs

