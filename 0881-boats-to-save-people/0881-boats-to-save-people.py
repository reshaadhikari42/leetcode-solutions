class Solution: 
    '''
    we use two pointer plus greedy
    since we need 2 people, this should scream 2 pointers
    we match smallest person with heaviest person and make 2 people collection <=limit
    if greater than limit, we move r -= 1
    if not we make the combination of those two and move both l and r
    we do this because we want to combine heavier and smaller person
    we don't want to combine two smaller person and leave 2 heavy people together bc that might be over limit
    '''
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort()
        counter = 0
        l, r = 0, len(people)-1
        while l <= r:
            if l == r: #one person remaining so count +=1
                counter += 1
                l += 1 #or r-=1 we just want it to go out of bounds next round
            else:
                if people[l] + people[r] <= limit:
                    counter += 1
                    l += 1
                    r -= 1
                else:
                    counter += 1
                    r -= 1
        return counter