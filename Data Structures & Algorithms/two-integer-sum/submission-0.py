class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        return_i, return_j = -1,-1

        for i in range(len(nums)):
            if return_i != -1:
                break

            for j in range(len(nums)):
                if return_j != -1:
                    break

                if (i != j) and (nums[i]+nums[j] == target):
                    return_i, return_j = i,j
                    break
        
        return [return_i,return_j]
                    

        