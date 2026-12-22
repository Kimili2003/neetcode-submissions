class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # left and right
        left = 0
        right = len(numbers)-1
        # if less than target then left ->, else right <-
        while left < right:
            if (numbers[left] + numbers[right] < target):
                left += 1
            elif (numbers[left] + numbers[right] > target):
                right -= 1
            elif (numbers[left] + numbers[right] == target):
                return [left+1, right+1]
            else:
                print ("I use the wrong method")
        # return the index for 2 elements