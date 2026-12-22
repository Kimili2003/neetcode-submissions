class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = []
        for i in s:
            if i.isalnum():
                cleaned.append(i)
        s = cleaned
        
        tail = len(s)-1
        #  for loop: get two side index, if .upper() is same then "" else return false
        for head in range (len(s)):
            if head == tail:
                s[head] = ""
            if s[head].upper() == s[tail].upper():
                s[head] = ""
                s[tail] = ""
                tail -= 1
            else:
                return False
        s = "".join(s)
        return s == ""
            