class Solution(object):
    def replaceDigits(self, s):
        newstr=""
        for i in range(len(s)):
            if s[i].isdigit():
                a = chr(ord(s[i-1]) +int(s[i]))
                newstr=newstr+a
            else:
                newstr=newstr+s[i]
        return newstr

