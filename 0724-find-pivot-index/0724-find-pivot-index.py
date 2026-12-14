class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        #here for PS we don't exclude first element. for SS we don't include the last 
        PS = [0] * (len(nums)) #[0,1,8,11,17,22]
        SS = [0] * (len(nums)) #[27,20,17,11,6,0]

        for i in range(1, len(PS)):
            PS[i] = PS[i-1] + nums[i-1]
        
        for i in range(len(SS)-2, -1, -1):
            SS[i] = SS[i+1] + nums[i+1]

        for i in range(len(SS)):
            if PS[i] == SS[i]:
                return i
        return -1