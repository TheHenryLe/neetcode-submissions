class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        list_s = list(s)
        list_t = list(t)
        print(list_s)
        print(list_t)

        list_s.sort()
        list_t.sort()
        print(list_s)
        print(list_t)

        if list_s == list_t:
            return True
        return False