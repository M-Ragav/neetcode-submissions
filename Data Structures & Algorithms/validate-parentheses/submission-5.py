class Solution:
    def isValid(self, s: str) -> bool:
        com = {'(':')','[':']','{':'}'}
        if len(s)%2==0:
            string_s = list(s)
            slack = []
            y = -1
            while y >= (-len(s)):
                if string_s[y] in com.values():
                    slack.append(string_s[y])
                else:
                    if len(slack)!=0 and com[string_s[y]] == slack.pop():
                        pass
                    else:
                        return False
                        break
                y -= 1
            return True if len(slack)==0 else False
        else:
            return False