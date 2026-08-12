class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        bool = False
        seen = []
        for num in nums:
            if num not in seen:
                seen.append(num)
            else:
                bool = True
                break
        return bool

        