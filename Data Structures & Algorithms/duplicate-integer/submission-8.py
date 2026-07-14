class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        freq={}
        for num in nums:
            freq[num]=freq.get(num,0)+1
        print(freq)

        for num in freq:
            if freq[num]>=2:
                return True
        return False