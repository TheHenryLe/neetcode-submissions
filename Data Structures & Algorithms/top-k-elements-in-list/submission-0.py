class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        #creates and initializes the dictionary of numbers and frequency
        frequency = {} 
        for num1 in nums:
            count = 0
            for num2 in nums:
                if num1 == num2:
                    count += 1
            frequency[num1] = count

        frequency = dict(sorted(frequency.items(), key = lambda item: item[1], reverse = True))
        top_k = list(frequency.keys())[:k]

        return top_k
