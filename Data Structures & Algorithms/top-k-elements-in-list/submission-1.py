'''
U - we have an array, and need a frequency map. Then we will return top k at the end. 
M - We need a freq map, which we can sort so that is not 
R - We loop 1 pass over all nums, then we sort, then return top k. 
E - we know K is atleast 1 and within num possibilities in nums, so we will never go out of bound from returning top K list.
'''
import heapq 
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {} 
        for num in nums:
            if num in dic:
                dic[num] += 1 
            else:
                dic[num] = 1
        return heapq.nlargest(k, dic.keys(), key=dic.get)

        