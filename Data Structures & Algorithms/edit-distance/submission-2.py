class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        #subproblem is like edit distance (i,j)
        # is equal the minimum number of edits 
        # that must be made to [0,i) of string 1 
        # to achieve [0,j) of string 2
        # md (i,j) = j      if i = 0
        #          = i      if j = 0
        #          = min ( md(i-1, j-1),  #substitute last char s1s2
        #                  md(i-1, j),    #delete last char of s1
        #                  md(i, j-1)  )  #add last char of s2 to s1

        #final solution is md(len(word1), len(word2))

        memo = {}
        def med(i,j):
            if (i,j) not in memo:
                if i == 0: 
                    memo[i,j] = j
                elif j == 0: memo[i,j] = i
                else:
                    if word1[i-1]==word2[j-1]:
                        memo[i,j] = med(i-1,j-1)
                    else:
                        a, b, c = med(i-1, j-1)+1, med(i-1,j)+1, med(i,j-1)+1
                        memo[i,j] = min(a,b,c)
            return memo[i,j]
        return med(len(word1), len(word2))
                