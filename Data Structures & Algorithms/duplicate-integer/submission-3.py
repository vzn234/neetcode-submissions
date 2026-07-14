class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        baseList = sorted(nums)
        print(baseList)
        uniqueList = sorted(list(set(nums)))
        print(uniqueList)

        if baseList == uniqueList:
            return False
        else:
            return True