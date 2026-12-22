class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Approach: use two pointers. The first traverses forward
        # in the array for a candidate number then a second binary
        # searches for the complement number

        # Will have O(nlogn) time complexity but O(1) space

        for i in range(len(numbers)):
            complement = target - numbers[i]
            start, end = 0, len(numbers) - 1
            while start <= end:
                mid = (start + end) // 2
                if complement == numbers[mid]:
                    if i != mid:
                        # Remember, 1-indexed
                        return [i + 1, mid + 1]
                    else:
                        start = start + 1
                if complement < numbers[mid]:
                    end = mid - 1
                elif complement > numbers[mid]:
                    start = mid + 1
        