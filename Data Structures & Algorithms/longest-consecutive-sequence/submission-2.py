class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Approach:
        # A list where its tail and head are considered as elements that
        # can be appended to with the current iterating element i
        # Could use a dictionary with head & tail keys that point to the same
        # list;
        # Maybe we could just do it by building only the length of the sequence.
        # Keys pointing to length are only deleted if their +-1 is absorbed

        # Dict is num --> (sequence length, linked num)
        # where num is either tail/head and linked num is the opposite
        length_dict = {}
        seen_dict = {}
        for i in range(len(nums)):
            # If sequence head is already in the dict
            if length_dict.get(nums[i]) is not None or nums[i] in seen_dict:
                continue
            # Replacing HEAD & TAIL
            elif length_dict.get(nums[i]-1) is not None and length_dict.get(nums[i]+1) is not None:
                # Get the tail of the head you replace (last place)
                # and the head of the tail you replace (first place)
                tailing_tup = length_dict.pop(nums[i] - 1)
                leading_tup = length_dict.pop(nums[i] + 1)
                # Update the last place (tail) and first place (head)
                length = tailing_tup[0] + leading_tup[0] + 1
                length_dict[tailing_tup[1]] = (length, leading_tup[1])
                length_dict[leading_tup[1]] = (length, tailing_tup[1])
                # mark as seen
                seen_dict[nums[i]] = True
            # Check if element is +1 of a key in the dict
            # E.G. REPLACING THE HEAD
            elif length_dict.get(nums[i] - 1) is not None:
                # New Key -> Old Key's sequence + 1
                tup = length_dict.pop(nums[i] - 1)
                length_dict[nums[i]] = (tup[0] + 1, tup[1])
                # Modify the connected Key sequence
                length_dict[tup[1]] = (tup[0] + 1, nums[i])
                # mark as seen
                seen_dict[nums[i]] = True
            # Otherwise check if element is -1 of a key in the dict
            # REPLACING THE TAIL
            elif length_dict.get(nums[i] + 1) is not None:
                # Same as above
                tup = length_dict.pop(nums[i] + 1)
                length_dict[nums[i]] = (tup[0] + 1, tup[1])
                length_dict[tup[1]] = (tup[0] + 1, nums[i])
                # mark as seen
                seen_dict[nums[i]] = True
            else:
                length_dict[nums[i]] = (1, nums[i])
                # mark as seen
                seen_dict[nums[i]] = True
        print(length_dict.values())
        # Didn't handle cases where length_dict is empty
        return max(length_dict.values())[0] if length_dict.values() else 0
