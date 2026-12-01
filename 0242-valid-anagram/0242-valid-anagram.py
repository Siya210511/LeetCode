#https://leetcode.com/problems/valid-anagram/solutions/3261552/easy-solutions-in-java-python-javascript-o3x5
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        
        frequency = [0] * 26
        for i in range(len(s)):
            frequency[ord(s[i])-ord('a')]+=1
            frequency[ord(t[i])-ord('a')]-=1
        for i in range(len(frequency)):
            if frequency[i]!=0:
                return False
        return True             