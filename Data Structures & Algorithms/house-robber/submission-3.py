class Solution:
    '''
    def rob(self, nums: List[int]) -> int:
        odds = 0
        evens = 0

        for i in range(0, len(nums)):
            if i % 2 == 0:
                evens += nums[i]
            else:
                odds += nums[i]
        
        return max(evens, odds)
    '''

    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])
        
        cache = [0] * len(nums)
        cache[0] = nums[0]
        cache[1] = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            cache[i] = max(cache[i - 2] + nums[i], cache[i-1])
        
        return max(cache)
        