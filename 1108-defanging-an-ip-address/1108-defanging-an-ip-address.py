class Solution(object):
    def defangIPaddr(self, address):
        string=""
        for i in address:
            if i==".":
                string+="[.]"
            else:
                string+=i
        return string

