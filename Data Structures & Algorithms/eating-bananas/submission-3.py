import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #it doesnt seem to matter what order the piles are eaten in
        #since you must pick each pile anyways
        #the issue of finding the minimum eating may be binsearch 
        #on k
        #time to eat all bananas 
        #  = num(piles) for p in piles, += ceil(p/k)
        #result k, time to eat all bananas w rate k-1 > h.
        #lower bound for k is time_to_eat(rate=k-1)>h
        #upper bound is time_to_eat(rate)<h;... like max(piles)? 
        #lower bound is like...1 to support binsearch

        #either can eat slower or needs to eat faster --> 
        #  if cant eat slower with k-1, done :) 
        #  if needs to eat faster, eat faster
        #  if needs to eat slower, eat slower
        lo, hi = 1, max(piles)
        def hours_to_eat(rate):
            s = 0
            for p in piles:
                s+= math.ceil(p/rate)
            return s
        while lo < hi:
            mid = lo + (hi-lo)//2
            h1 = hours_to_eat(mid)
            if h1 <= h:
                hi = mid
            else:
                lo = mid+1
        return lo

