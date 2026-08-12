class Solution:
    def isValid(self, s: str) -> bool:

        return_value = True
        valid_begin = "[{("
        valid_end = "]})"
        correspondence = {
            ")":"(",
            "}":"{",
            "]":"["
        }

        holding_list = []


        for char in s:
            if char in valid_begin:
                holding_list.append(char)
            else:
                if len(holding_list)== 0:
                    return_value = False
                    break

                if correspondence[char] != holding_list[-1]:
                    return_value = False
                    break
                    
                holding_list.pop()

            print(holding_list)

        if len(holding_list) != 0:
            return_value = False
        
        return return_value
