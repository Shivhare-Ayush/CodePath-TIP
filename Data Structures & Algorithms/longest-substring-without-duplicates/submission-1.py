'''
U - We get a string, we find the longest unique substring
M - string operations, sliding window?, 
p - we only need to make 1 set. Then when we are sliding across the string, we can do operations on the set based on program state. We end once right has reached the string length
I- 
R- Runtime should be O(N) instead of O(n^2) for making a new set every turn 
E - 
'''
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        max_len = 0
        seen = set()
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            max_len = max(max_len, 1 + right - left)
        return max_len 
            
        