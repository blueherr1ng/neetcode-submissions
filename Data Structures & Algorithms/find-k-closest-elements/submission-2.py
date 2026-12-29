class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l,r=0,k-1
        window=[]
        totdiff=0
        for i in range(k):
            window.append(arr[i])
            totdiff += abs(arr[i]-x)
        while r < len(arr):
            #if sliding the window makes a worse result
            #or if the right is already at the end 
            #return
            if r == len(arr)-1:
                return arr[l:]
            if arr[l]!=arr[r+1] and abs(arr[l]-x) <= abs(arr[r+1]-x):
                return arr[l:r+1]
            l,r = l+1,r+1
        return arr[l:]
