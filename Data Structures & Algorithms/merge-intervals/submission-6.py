class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        #sort all of the intervals by left index  
        ints = list(intervals) #i dont wanna be destructive ngl
        ints = sorted(ints, key = lambda x : x[0]) 
        print (ints)
    
        #pairwise compare the "first two" until satisfied
        contains = lambda i1, i2: not (i2[1] < i1[0] or i1[1] < i2[0])
        i = 0
        n = len(ints)
        while i < n-1:
            #intervals do not contain each other, compare next pairwise
            if not contains(ints[i], ints[i+1]): 
                i+=1
            #intervals do overlap, merge them by taking
            #min of left and max of right
            else:
                i0 = ints.pop(i)
                ints[i] = [min(i0[0], ints[i][0]), max(i0[1], ints[i][1])]
                n-=1
        return ints

