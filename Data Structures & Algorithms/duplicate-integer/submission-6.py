class Solution:
    # Can be solved in O(n) time and space.
    # Let's use a hash map to link a value with its number of occurences
    def hasDuplicate(self, nums: List[int]) -> bool:
        if (len(nums) <= 1):
            return False
        nums_dict = {}
        for num in nums:
            num_occurences = nums_dict.get(num)
            # If the key is not in the dictionary (None returned)
            # Insert it with '1' occurence so far
            if (not num_occurences):
                nums_dict[num] = 1
                continue
            # If the key is in the dictionary with >1 occurence, 
            # there is a duplicate so return True.
            else:
                return True
        return False
            