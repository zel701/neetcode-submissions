class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        res = False
        h = len(board)
        w = len(board[0])
        def backtrack(i,j,idx):
            nonlocal res
            if res == True:
                return
            if board[i][j]!=word[idx]:
                return
            if idx == len(word)-1:
                
                res = True
                return
            else:
                current = board[i][j]
                board[i][j] = ""
                if i-1>=0:
                    backtrack(i-1,j,idx+1)
                if i+1<h:
                    backtrack(i+1,j,idx+1)
                if j-1>=0:
                    backtrack(i,j-1,idx+1)
                if j+1<w:
                    backtrack(i,j+1,idx+1)
                board[i][j] = current
        for i in range(h):
            for j in range(w):
                if board[i][j] == word[0]:
                    backtrack(i,j,0)
        return res




        