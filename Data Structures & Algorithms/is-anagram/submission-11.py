class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False

        count = [0] * 26

        for i in range(len(s)):
            count[ord(s[i])-ord('a')] +=1
            count[ord(t[i])-ord('a')] -=1

        for val in count:
            if(val!=0):
                return False
        return True

        # declared 26 length array to keep track 
        # ordinal of char - ordinal of 'a' = nth element 
        # + on s - on t , so 0 on final means anagram 