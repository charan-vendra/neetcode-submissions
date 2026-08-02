class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # length should be same
        if len(s) != len(t):
            return False
        
        dict1 = {}
        dict2 = {}
        for i in s:
            dict1[i] = dict1.get(i, 0) + 1
        for i in t:
            dict2[i] = dict2.get(i, 0) + 1
        
        for i in dict1.keys():
            if not dict2.get(i) or dict1[i] != dict2[i]:
                return False

        return True
