class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set) # key(row index): value(numbers in that row)
        cols = defaultdict(set) # key(row index): value(numbers in that col)
        sqaure = defaultdict(list) # key(tuple(row//3, col//3)): value(numbers in that sqaure)

        for row_index, row in enumerate(board):
            for col_index, number in enumerate(row):
                # Row Check
                if number == ".":
                    continue

                if number in rows[row_index]:
                    return False
                rows[row_index].add(number)

                
                if number in cols[col_index]:
                    return False
                cols[col_index].add(number)

                cur_sqaure = (row_index//3, col_index//3)

                if number in sqaure[cur_sqaure]:
                    return False
                
                sqaure[cur_sqaure].append(number)
        return True
                
