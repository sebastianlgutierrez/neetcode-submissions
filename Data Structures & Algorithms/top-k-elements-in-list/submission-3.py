class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Approach:
        # Possibly....
        # 1. Iterate through the array, add each distinct # and its
        # occurence count to a dict mapping element -> occurences
        # 2. Naive Option: extract dict items, somehow sort by 
        # value (occurence count) and return a sublist of last k
        # elements
        nums_dict = {}
        for num in nums:
            if num not in nums_dict:
                nums_dict[num] = 1
            else:
                nums_dict[num] += 1
        # Extract, sort and return
        nums_counted = list(nums_dict.items())
        # Reverse tuple order to sort by occurences, then sort
        for i in range(len(nums_counted)):
            nums_counted[i] = nums_counted[i][::-1]
        nums_counted = sorted(nums_counted)
        # Now return only the second tuple value (elements in nums)
        result = []
        for i in range(len(nums_counted)):
            result.append(nums_counted[i][1])
        return result[len(nums_counted):-k-1:-1]
        