class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        sorted_nums = sorted(nums)
        triplets = []
        i = 0
        j = i+1
        k = len(nums)-1
        while i < len(nums) - 2:
                while j < k:
                    
                    if sorted_nums[i] + sorted_nums[j] + sorted_nums[k] < 0:
                        j += 1
                    elif sorted_nums[i] + sorted_nums[j] + sorted_nums[k] > 0: 
                        k -= 1
                    else: 
                        candidate = [sorted_nums[i],sorted_nums[j],sorted_nums[k]]
                        if candidate not in triplets:
                            triplets.append(candidate)
                        j+=1
                i += 1
                j = i+1
                k = len(nums)-1
    
        return(triplets)
