class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        products = []

        for i in range(len(nums)):
            inclusion_list = [1] * len(nums) #has multiple 1's for len(nums) times
            inclusion_list[i] = 0
            pre_product = [x * y for x,y in zip(inclusion_list, nums) if x != 0]

            current_product = 1
            for num in pre_product:
                current_product *= num
            
            products.append(current_product)
        
        return products