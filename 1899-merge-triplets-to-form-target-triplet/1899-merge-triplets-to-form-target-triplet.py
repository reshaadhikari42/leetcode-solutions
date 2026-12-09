class Solution:
    '''
    the first thought was to produce all combinations in DP sytle
    upon thinking, i think, we should not consider the triplets that don't have either of a,b, or c matching with the target
    we can exclude those. but others we have to include
    thats all i could come up with...
    the exponential solution is probably worse that any other thing you can do
    maybe we count how many num match with target and if it has even 1 matching, we match them?
    since we gonna take max, we can merge triplet 1 or 2 or 3 in any order and we should still get the answer
    and for smaller val, it don't matter, cause if we find the match, it will be maxed to match if we avoid bigger num
    we also don't need to focus on any triplet that has even one num bigger than target cause taking max of that will mess it up
    '''
    def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:
        a,b,c = target
        curra, currb, currc = 0,0,0
        for x,y,z in triplets:
            if x > a or y > b or z > c:
                continue #ignore such
            curra = max(curra, x)
            currb = max(currb, y)
            currc = max(currc, z)
            if a== curra and b == currb and c == currc:
                return True
        return False