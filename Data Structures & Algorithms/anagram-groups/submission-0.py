class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for word in strs:
            formatted_chars = "".join(sorted(word))
            if formatted_chars not in anagrams.keys():
                anagrams[formatted_chars] = [word]
            else:
                anagrams[formatted_chars].append(word)
                
        group_anagrams = []
        for anagrams in anagrams.values():
            group_anagrams.append(anagrams)
            
        return group_anagrams