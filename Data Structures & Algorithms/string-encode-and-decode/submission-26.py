class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        return "你" + "你".join(strs)

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        return s[1:].split("你")