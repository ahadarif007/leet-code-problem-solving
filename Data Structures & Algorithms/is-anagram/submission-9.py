class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False


        sMap, tMap = {}, {} # declaring empty hashset

        for i in range(len(s)):
            # taking out char in s1 and t1 variable 
            s1= s[i]
            t1=t[i]

            # if exist +=1 val , otherwise set 1 
            # sMap and tMap is char count map, char, count 
            # in short sMap[s1] = 1 + sMap.get(s1, 0) # if s1 exist set 1, or +=1 

            if s1 in sMap:
                sMap[s1] +=1
            else:
                sMap[s1] = 1

            if t1 in tMap:
                tMap[t1] +=1
            else:
                tMap[t1] = 1

        return sMap==tMap
        