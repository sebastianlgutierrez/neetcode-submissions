class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Approach: use a hash set to deduplicate, 
        # then a base-to-head traversal loop

        # Track the longest sequence. 
        numset = set(nums)
        longest = 0

        for num in numset:
            length = 1
            # A number is part of a sequence of consecutives if its -1
            # is present in the set
            # Ideally start at the base of sequence—so a number that 
            # does not have its -1 present in the set
            if num - 1 not in numset:
                while num + length in numset:
                    length += 1
            longest = max(longest, length)
        
        return longest
                