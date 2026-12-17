class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
            haveLook = set()
            for a in nums:
                if (a in haveLook):
                    return True
                else:
                    haveLook.add(a)
            return False