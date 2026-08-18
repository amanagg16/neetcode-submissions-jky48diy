class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res = ""
        
        def dfs(n):
            nonlocal res
            if n <= 26:
                res += chr(64+n)
                return
            
            multiple = n // 26
            res += chr(64+multiple)
            n = n - 26*multiple
            dfs(n)
        
        dfs(columnNumber)
        return res