class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ssmap = {} # {target_sorted : [target, target]}
        for target in strs:
            target_sorted = str(sorted(target))
        # compare: if not in add new target_sorted else append in the [target_sorted]
            if target_sorted in ssmap:
                ssmap[target_sorted].append(target)
            else:
                ssmap[target_sorted] = [target]
        # convert the output
        ans = []
        for (k,v) in ssmap.items():
            
            ans.append(v)

        return ans