class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        sol = []
        for n in nums:
            if n == val: continue
            sol.append(n)
        print(sol)
        for i in range(len(sol)):
            nums[i] = sol[i]
        return len(sol)
