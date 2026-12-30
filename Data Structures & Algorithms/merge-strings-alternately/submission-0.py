class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
            mer = []
            i, j = 0, 0

            while i < len(word1) and j < len(word2): 
                    mer.append(word1[i])
                    mer.append(word2[j])
                    i += 1
                    j += 1

            mer.append(word1[i :])
            mer.append(word2[j:])
            return "".join(mer)

