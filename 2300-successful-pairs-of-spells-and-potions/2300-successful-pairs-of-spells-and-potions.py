class Solution:
    '''
    binary search problem that i identified myself
    we need to sort potions and loop over it with each from spells
    find the one that works and the ans will be len(potions)-indx that worked
    we don't need to sort spells. initial idea was that if we sort spells and spells[i] has all potions successful, then spells[i+1:] won't need additional checking
    but actually if we sort spells, we need a hashmap to store its inital pos
    and also that kind of case is fewer. lesser advantages with sorting spells than not sorting them
    make sure what you're returning and pointing to in binary search though
    '''
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()

        def binarySearch(num):
            l,r = 0, len(potions)-1
            while l<= r:
                mid = (l+r)//2
                if num* potions[mid] >= success:
                    r = mid - 1
                else:
                    l = mid + 1
            return l

        res = [0] * len(spells)
        for i in range(len(spells)):
            ans_index = binarySearch(spells[i])
            res[i] = len(potions)-ans_index
        return res