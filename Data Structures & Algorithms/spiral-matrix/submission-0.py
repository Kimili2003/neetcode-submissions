class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        if not matrix or not matrix[0]:
            return []

        length = len(matrix[0])  # remaining columns
        width = len(matrix)      # remaining rows
        currentStepLen = -1      # start one step left of (0, 0)
        currentStepW = 0
        ans = []
        direction = 1            # 1 for right/down, -1 for left/up

        while length > 0 and width > 0:
            # Move horizontally (right if 1, left if -1)
            for _ in range(length):
                currentStepLen += direction
                ans.append(matrix[currentStepW][currentStepLen])
            width -= 1  # one row is now completely visited

            # Move vertically (down if 1, up if -1)
            for _ in range(width):
                currentStepW += direction
                ans.append(matrix[currentStepW][currentStepLen])
            length -= 1  # one column is now completely visited

            direction *= -1  # flip direction

        return ans