class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows=[]
        for _ in range(9):
            rows.append(set())
        columns=[]
        for _ in range(9):
            columns.append(set())
        boxes=[]
        for _ in range(9):
            boxes.append(set())
        for row in range(9):
            for column in range(9):
                
                value=board[row][column]
                if value==".":
                    continue
                box=(row//3)*3+column//3
                if value in rows[row] or value in columns[column] or value in boxes[box]:
                    return False
                rows[row].add(value)
                columns[column].add(value)
                boxes[box].add(value)
        return True