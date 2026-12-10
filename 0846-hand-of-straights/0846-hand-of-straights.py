class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        hMap = defaultdict(int)
        heap = list(set(hand))
        for i in range(len(hand)):
            hMap[hand[i]] += 1
        heapq.heapify(heap)


        while heap:
            smallest = heap[0]
            group = 0
            while heap and group < groupSize:
                hMap[smallest] -= 1

                if hMap[smallest] == 0 and heap[0] != smallest:
                    return False
                elif hMap[smallest] == 0 and heap[0] == smallest:
                    heapq.heappop(heap)
                group += 1
                if group < groupSize and (smallest + 1) not in hMap and hMap[smallest + 1] == 0:
                    return False
                else:
                    smallest = smallest + 1

        return True