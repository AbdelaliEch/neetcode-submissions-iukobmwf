class Solution:

    def encode(self, strs: List[str]) -> str:
        lst = []
        for s in strs:
            lst.append(str(len(s)))
            lst.append("#")
            lst.append(s)
        return "".join(lst)


    def decode(self, s: str) -> List[str]:
        print(s)
        res = []
        i = 0
        while i < len(s):
            j = i
            while j < len(s) and s[j] != "#":
                j+=1
            length = int(s[i:j])

            i = j + 1 + length

            res.append(s[j + 1 : i])
        
        return res

