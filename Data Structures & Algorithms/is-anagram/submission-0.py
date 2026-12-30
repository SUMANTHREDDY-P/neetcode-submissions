class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_list ={}
        t_list = {}
        for i in s:
            s_list[i] = 1 + s_list.get(i , 0)
        for i in t:
            t_list[i] = t_list.get(i,0) + 1
        return s_list == t_list