class Solution:
    '''
    def coinChange(self, coins: List[int], amount: int) -> int:
        numCoins = 0
        coins.sort()

        for c in range(len(coins) - 1, -1, -1):
            while amount - coins[c] >= 0:
                numCoins += 1
                amount -= coins[c]

            if amount == 0:
                return numCoins
        
        return -1
    '''

    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0

        dp = [0.5] * (amount + 1)
        dp[0] = 0
        
        def solvedp(n):
            if dp[n] != 0.5:
                return dp[n]

            minimum = math.inf

            for c in coins:
                if n - c >= 0:
                    dp[n-c] = solvedp(n - c)
                    minimum = min(dp[n-c] + 1, minimum)
            return minimum
        
        answer = solvedp(amount)
        if answer == math.inf or answer == False:
            return -1
        else:
            return answer
