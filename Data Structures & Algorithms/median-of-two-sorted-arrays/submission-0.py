class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        half = (m+n)//2
        lo, hi = 0, m

        while lo <= hi:
            x = lo + (hi-lo)//2 #how many elems to take from nums1
            y = half-x  #how many elems to take from nums2

            #use inf as a marker for oob
            l1 = nums1[x-1] if x > 0 else float("-inf")
            r1 = nums1[x]   if x < m else float("inf")
            l2 = nums2[y-1] if y > 0 else float("-inf")
            r2 = nums2[y]   if y < n else float("inf")
            p1, p2 = max(l1,l2), min(r1,r2)
            #is valid partition:
            if p1 <= p2:
                #case on odd / even length
                if (m+n)&1: return p2
                else: return (p1 + p2)/2
            elif l1 > r2:
                hi = x-1
            else:
                lo = x+1
        return -1



        