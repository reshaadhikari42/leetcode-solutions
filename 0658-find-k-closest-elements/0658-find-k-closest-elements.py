class Solution:
    '''
    using binary search to find index of x if exists or l,r if doesn't
    then using two pointers to find the closest elements
    '''
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l, r = 0, len(arr)-1
        ans = float('inf')
        while l<=r:
            mid = (l+r)//2
            if arr[mid] == x:
                ans = mid
                break
            elif x > arr[mid]:
                l = mid + 1
            else: #x < arr[mid]
                r = mid - 1

        #2nd part
        counter = 0
        left, right = 0, 0
        if ans != float('inf'): #if found, ans != infinity
            left = mid - 1
            right = mid + 1
            counter += 1 #x itself is counted
        else: #if x not found
            left = r #bc when binary search ends r < l
            right = l

        while counter < k: #since k elements are guaranteed to be found, exit when equal
            #if x is smaller than arr[0] then l will be -1.
            #if x is bigger than arr[-1] then r will be len(arr)
            #so we need to check out of bounds
            left_distance = abs(x - arr[left]) if left >=0 else float('inf')
            right_distance = abs(x - arr[right]) if right < len(arr) else float('inf')
            if left_distance <= right_distance: #if its equal we check if arr[left] < arr[right] and since its sorted, its always true
                left -= 1
            else:
                right += 1
            counter += 1

        return arr[left+1:right] #exclusve. don't include left or right because we move the pointer before exiting. 
