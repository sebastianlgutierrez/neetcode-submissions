class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # We could potentially take this approach: 
        # 1. iterate through the strings in the list
        # 2. For each, compare it to the result list and append it to 
        # an existing list if it is an anagram, or create a new list 
        # for a new anagram --> O(n^2) worst case

        # Or we could do:
        # 1. iterate through the strings in the list
        # 2. call a method to sort the characters in the string
        # (will always return the same string for anagrams)
        # 3. append the string to a dictionary using the sorted string
        # as a hash key
        # 4. After loop, extract values from dict and return nested list
        # O(n) average

        strs_dict = {}
        for s in strs:
            # Create a hash
            s_sorted = sorted(s)
            s_hash = ""
            for char in s_sorted:
                s_hash = s_hash + char
            if s_hash not in strs_dict:
                strs_dict[s_hash] = [s]
            else:
                strs_dict[s_hash].append(s)
        return list(strs_dict.values())
