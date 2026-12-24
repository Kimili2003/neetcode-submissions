class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums = sorted(nums)
        for i in range(len(nums)):
            left = i+1
            right = len(nums)-1
            while left < right:
                if nums[left] + nums[right] + nums[i] < 0 :
                    left += 1
                elif nums[left] + nums[right] + nums[i] > 0 :
                    right -= 1
                elif nums[left] + nums[right] + nums[i] == 0:
                    beadd = sorted([nums[left], nums[right], nums[i]])
                    if beadd not in ans:
                        ans.append(beadd)
                    left += 1
                    right -= 1
                else:
                    break
        
        return ans
                


