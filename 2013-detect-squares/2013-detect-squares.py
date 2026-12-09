class DetectSquares:
    '''
so to check if its a square, we actually don't need all 4 coordinates
actually we are already given one query coordinate. now we need 4
but since they're parallel to x and y axis, its not going to be a crazy rotated square
if we check another coordinate, we can determine the next 2 coordinates and we can check if they exist in hashmap or not
we can simply calculate distance and get the other two coordinates
for eg: our query pt is [1,0] and we have [1,1], [0,1],[1,0],[5,6]. here we have a square.
we will loop thru the hashmap and count the values of coordinates with distances same as our two points
but when we loop thru the hashmap, we will see [1,1] and then look for two other coordinates: [0,1] and [1,0] and we add it to res
and then next round, we will look at [0,1] and this is also valid so it will again count this and [1,1], [1,0]...
but this was already counted.. we can't match every coordinates that has distance of a side with our query
so we only either look at top.. and that top coordinate will look for its two other points
and else will look at bottom.. and that will look for two other pts. anything else that doesn't share top or bottom coordinates with query can totally be disregarded
'''
    def __init__(self):
        self.counter = defaultdict(int)       

    def add(self, point: list[int]) -> None:
        self.counter[tuple(point)] += 1        

    def count(self, point: list[int]) -> int:
        a,b = point
        res = 0 
        for x,y in self.counter:
            if x == a and y != b: #if y == b and x == a then thats same pt it cannot form a square
                #find the other two cooordinates
                dist = abs(y-b)
                if (x+dist, y) in self.counter and (a+dist, b) in self.counter: # horizonatl side square
                    res += self.counter[(x,y)] * self.counter[(a+dist, b)] * self.counter[(x+dist, y)]
                #use if instead of elif bc both left and right can exist simultaneously...
                if (x - dist, y) in self.counter and (a - dist, b) in self.counter: #left horizontal side square
                    res += self.counter[(x, y)] * self.counter[(x - dist, y)] * self.counter[(a - dist, b)]
                else: #any other pt that doesn't have x or y coordinates matching with query so can't have a square
                    continue
        return res


# Your DetectSquares object will be instantiated and called as such:
# obj = DetectSquares()
# obj.add(point)
# param_2 = obj.count(point)