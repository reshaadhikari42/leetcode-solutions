class Solution:
    #not using slicing or concat to avoid extra memory and time
    def mergeAlternately(self, word1: str, word2: str) -> str:
        minLength = min(len(word1), len(word2))
        res = [] #not using concat bc that creates a new string everytime
        for i in range(minLength):
            res.append(word1[i])
            res.append(word2[i])

        #if one string is longer than another
        if len(word1) > minLength:
            for i in range(minLength, len(word1)):
                res.append(word1[i])
        elif len(word2) > minLength:
            for i in range(minLength, len(word2)):
                res.append(word2[i])

        return ''.join(res)
