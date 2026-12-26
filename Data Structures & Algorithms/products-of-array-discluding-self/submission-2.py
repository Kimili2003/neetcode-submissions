class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = []
        pre = []
        post = []
        FirstTime = True
        for i in range(len(nums)):
            if FirstTime:
                pre.append(nums[i])
                post.append(nums[len(nums)-1-i])
                FirstTime = False
            else:
                pre.append(pre[-1] * nums[i])
                post.append(post[-1] * nums[len(nums)-1-i])
        post.reverse()
        for i in range(len(nums)):
            if i == 0:
                ans.append(post[i+1])
            elif i == len(nums) - 1:
                ans.append(pre[i-1])
            else:
                ans.append(pre[i-1]*post[i+1])
        return ans