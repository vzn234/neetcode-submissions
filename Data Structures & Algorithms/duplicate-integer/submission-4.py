class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        baseList = sorted(nums)
        uniqueList = sorted(list(set(nums)))

        if baseList == uniqueList:
            return False
        else:
            return True