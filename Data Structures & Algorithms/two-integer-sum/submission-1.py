class Solution:
    # Time O(n) and Space average O(n) with n as len(nums)
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) == 2:
            return [0,1]
        # Dict mapping nums[i] -> (i, value)
        nums_dict = {}
        for i in range(len(nums)):
            # Only adds an entry if number is not already in dict
            if nums_dict.get(nums[i]) is None:
                # Use a tuple to store nums[i]'s index, counterpart
                nums_dict[nums[i]] = (i, target - nums[i])
            # To handle cases where two duplicate numbers sum to target
            if nums[i] + nums[i] == target:
                # If respective indices don't align
                if nums_dict[nums[i]][0] != i:
                    return sorted([i, nums_dict[nums[i]][0]])
            # If we can find nums[i]'s corresponding value already:
            else:
                counterpart = nums_dict.get(nums_dict[nums[i]][1])
                if counterpart is not None:
                    # We have found two valid numbers that sum to target
                    return sorted([i, counterpart[0]])

            