class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ssmap = {}
        for tar in nums:
            if tar in ssmap:
                ssmap[tar] += 1
            else:
                ssmap[tar] = 1
        sorted_desc = dict(sorted(ssmap.items(), key=lambda item: item[1], reverse=True))
        ans=[]
        for ks,vs in sorted_desc.items():
            ans.append(ks)
            k -= 1
            if (k <= 0):
                break

        return ans


