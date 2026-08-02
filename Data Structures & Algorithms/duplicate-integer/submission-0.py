class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        noted = {}
        for i in nums:
            if noted.get(i):
                noted[i] += 1
            else:
                noted[i] = 1
        for i in noted.values():
            if i > 1:
                return True
        return False
        