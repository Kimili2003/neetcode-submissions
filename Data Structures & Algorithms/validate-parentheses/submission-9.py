class Solution:
    def isValid(self, s: str) -> bool:
        ans = []
        checkmap = {')' : '(', ']' : '[', '}' : '{'}

        for target in s:
            # check if is closing
            if target in checkmap:
                if ans and checkmap[target] == ans[-1]:
                    ans.pop()
                else:
                    return False

            else:
                ans.append(target)

        return True if len(ans) == 0 else False

