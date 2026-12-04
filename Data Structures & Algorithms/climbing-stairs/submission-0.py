class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        if n == 2:
            return 2

        answerTable = [0] * n
        answerTable[0] = 1
        answerTable[1] = 2

        for i in range(2, n):
            answerTable[i] = answerTable[i - 1] + answerTable[i - 2]
        
        return answerTable[n-1]

