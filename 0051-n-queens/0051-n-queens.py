class Solution(object):
    def solveNQueens(self, n):
        """
        :type n: int
        :rtype: List[List[str]]
        """
        colindex=0
        ans=[]
        board = [['.' for _ in range(n)] for _ in range(n)]
        
        def solve(n,colindex,board,ans):
            if colindex>=n:
                temp=[]
                for i in range(n):
                    temp.append(''.join(board[i]))
                ans.append(temp[:])
                return
            for rowindex in range(n):
                if issafetoplace(rowindex,colindex):
                    #Place queen 
                    board[rowindex][colindex]="Q"
                    solve(n,colindex+1,board,ans)
                    #Backtracking
                    board[rowindex][colindex]="."
        def issafetoplace(rowindex,colindex):
            row=rowindex
            col=colindex
            while col>=0:
                if board[row][col]=="Q":
                    return False
                col-=1

            #lef upper col
            row=rowindex
            col=colindex
            while row>=0 and col>=0:
                if board[row][col]=="Q":
                    return False
                row-=1
                col-=1
            #left down diagnol
            row=rowindex
            col=colindex
            while row<n and col>=0:
                if board[row][col]=="Q":
                    return False
                row+=1
                col-=1
            
            return True
        solve(n,colindex,board,ans)
        return ans
    



        