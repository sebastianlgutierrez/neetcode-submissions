class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Approach: Find the product of all the numbers in the array;
        # For each element in the array, divide that product found
        # by that element and append the result to output

        # Doesn't work for 0: but should work for everything but. 
        # So a naive solution patching 0 may not be a bad idea.
        product = 1
        zero_count = 0
        for num in nums:
            if num != 0:
                product *= num
            else:
                zero_count += 1
        # Create output list
        output = []
        # Account for a full zero output
        if zero_count >= 2:
            output = [0] * len(nums)
        # Otherwise consider zero_count = 1 || 0 cases
        elif zero_count == 1:
            for num in nums:
                if num == 0:
                    output.append(product)
                    continue
                output.append(0)
        else: 
            for num in nums:
                # Using integer division to truncate
                output.append(product // num)
        return output
        # Should be O(2n) -- O(n) time and O(n) space
        # Repeated integer object creation for large lists may cause strain