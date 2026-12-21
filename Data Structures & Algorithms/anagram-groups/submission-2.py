'''
U- Sublists for each anagram, given a list of strings 
M- An anagram can be discovered by sorting a word by alphabetical to remove any order discrepencies. Then all words of same key are grouped to sublists. 
P- I will loop across all words once. calculating the aphabetical order of the word. Then checking that against our dict of keys. If key is new create it with a list as value. If key exists append to value. Then at the end return list of all values. 
I - 
R - 
E - string length can be empty, so if its empty set as key = "" and value = [""]. 
No need to normalize the case of letters, its all lowercase. 
'''
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}
        for word in strs:
            sorted_word = "".join(sorted(word))
            if sorted_word in dic:
                dic[sorted_word].append(word)
            else:
                dic[sorted_word] = [word]
        return list(dic.values())