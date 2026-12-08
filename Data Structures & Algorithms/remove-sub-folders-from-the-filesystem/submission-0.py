class Solution:
    def removeSubfolders(self, folder: List[str]) -> List[str]:
        folder_set=set(folder)
        res=[]
        for c in folder:
            res.append(c)
            for i in range(len(c)):
                if c[i]=="/" and c[:i] in folder_set:
                    res.pop()
                    break
        return res