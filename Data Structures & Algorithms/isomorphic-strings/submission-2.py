class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        hashmap = {}
        dict1 = {}
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            if (s[i] in hashmap and hashmap[s[i]] != t[i]) or (t[i] in dict1 and dict1[t[i]] != s[i]):
                return False
            hashmap[s[i]] = t[i]
            dict1[t[i]] = s[i]   
        return True        
                       

