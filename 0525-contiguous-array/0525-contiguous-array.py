class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        '''
        change 0 to -1 and then find prefix sum
        if PS[i] == 0 then ans is i+1
        if PS[i] == PS[j] then ans is j-i. max is j-i
        '''
        for i in range(len(nums)):
            if nums[i] == 0:
                nums[i] = -1
        
        PS = [0] * len(nums)
        PS[0] = nums[0]
        for i in range(1, len(PS)):
            PS[i] = PS[i-1] + nums[i]

        #using hMap to store the earliest indices possible
        hMap = {}
        ans, mAns = 0, 0
        for i in range(len(PS)):
            if PS[i] == 0:
                ans = i + 1
            else:
                if PS[i] not in hMap:
                    hMap[PS[i]] = i
                else:
                    ans = i - hMap[PS[i]]
            mAns = max(ans, mAns)
        return mAns

        
