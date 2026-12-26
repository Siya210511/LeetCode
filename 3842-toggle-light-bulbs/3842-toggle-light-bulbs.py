#https://leetcode.com/problems/toggle-light-bulbs/solutions/8661744/0ms-beats-10000-easy-approach-c-java-jav-ibh2
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        c=[0]*(101)
        for bulb in bulbs:
            c[bulb]+=1
        result=[]
        for i in range(1,101):
            if c[i] & 1:
                result.append(i)
        return result