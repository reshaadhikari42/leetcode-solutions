class Solution:
    '''
apparently this is a prefix sum question. so first we find prefix sum array
after that we loop thru prefix sum and create a hashMap (to count frequency of prefixSum)
we then calculate difference = PS[j] - k
if diff exists in hMap then we add ans + hMap[diff] as hmap is the count of the answer
another case is if PS[j] == k. this means PS[j] is k already. we did not have to find a difference bc prefix sum from beginning of 0 to j already is k
then in this case ans += 1
we return ans at the end
'''
    def subarraySum(self, nums: List[int], k: int) -> int:
        PS = [0] * len(nums)
        PS[0] = nums[0]
        sum = 0
        for i in range(1,len(nums)):
            PS[i] = nums[i] + PS[i-1]

        count = 0
        hMap = {}
        for i in range(len(nums)):
            if PS[i] == k:
                count +=1
            
            diff = PS[i] - k
            if diff in hMap:
                count += hMap[diff]
            #add PrefixSum to hMap
            if PS[i] in hMap:
                hMap[PS[i]] += 1
            else:
                hMap[PS[i]] = 1
        return count