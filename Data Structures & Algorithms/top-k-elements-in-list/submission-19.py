class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        ans = []
        for i in nums:
            
            if i in count:
                count[i] += 1
            else:
                count[i] = 1
        
        sorted_desc = dict(sorted(count.items(), key=lambda item: item[1], reverse=True))
        
        for i,v in sorted_desc.items():
            if k == 0:
                break
            ans.append(i)
            k -= 1
        
        return ans
