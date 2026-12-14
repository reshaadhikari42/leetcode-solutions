class Solution:
    '''
    apparently a lot of subarray problems are prefix sum qns
    imagine an array: [4,2,3,5 ,1 ,0 ,1], target = 6
    we form a PS arr: [4,6,9,14,15,15,16]
    now we loop thru PS array and subtract each element by 6
    when we are at 15, and 15-6 is 9. this gives one subarray whose sum is 6
    how?
    look at the index of 15 and match with original array: 15 is PS of this subarray: [4,2,3,5,1] this sumns to 15
    and 16- 6 gives 9. we have 9 in the PS. what is the sum subarray that gives 9? this: [4,2,3].
    now since we subtracted the 15-6, its like subtracting those two subarrays: [4,2,3,5,1] -[ 4,2,3]. we get [5,1]
    which is 6
    the subtracting part is like 2 sums logic. we subtract diff = PS[i] - target and see if diff in hashmap
    we keep the counter of all PS elements and the counter is the total that we have

    for a much simpler case like if PS[i] == target like 6 is in PS directly, it means [4,2] is a subarray and this is directly there so we don't need to subtract
    we only subtract to see if the subarray lies in the middle of the main array. if it is at the front or the prefix sum itself, then no need to subtract. this is an easy case
    we just counter += 1.
    '''
    def subarraySum(self, nums: List[int], k: int) -> int:
        PS = [0] * len(nums)
        PS[0] = nums[0]
        for i in range(1, len(nums)):
            PS[i] = PS[i-1] + nums[i]

        hMap = {}
        count = 0
        for i in range(len(PS)):
            if PS[i] == k:
                count += 1
            diff = PS[i] - k
            if diff in hMap: #check chai diff garne
                count += hMap[diff]

            if PS[i] in hMap: #j cha tei halne like in 2 sum
                hMap[PS[i]] += 1
            else:
                hMap[PS[i]] = 1

        return count