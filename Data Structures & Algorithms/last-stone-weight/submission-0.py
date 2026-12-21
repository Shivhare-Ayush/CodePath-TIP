'''
U - pick top 2 heaviest stones, break the heaviest one 
M - Picking the top 2 from list every turn means heap. 
P - I will keep looping while the heap has > 1 element. 
I - To get a min heap to work for maxheap, negate all the values of your original list 
R - 
E -  
'''
import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            y = -heapq.heappop(stones)
            x = -heapq.heappop(stones)
            if x > y: 
                x -= y 
                heapq.heappush(stones, -x)
            elif y > x:
                y -= x
                heapq.heappush(stones, -y)
        return -stones[0] if stones else 0
            


        print(y)
        