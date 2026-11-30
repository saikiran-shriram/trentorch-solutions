import copy
def shallow_copy(lst: list) -> list:
    """
    Return a NEW list object with the same elements as `lst`
    (the elements themselves are shared, not copied). Use the
    copy() method.
    """
    l2 = lst.copy()
    return l2


def deep_copy(nested: list) -> list:
    """
    Return a fully independent copy of `nested`: a new list
    whose inner lists (at every depth) are also new objects.
    Use copy.deepcopy (import the copy module at the top of
    your solution).
    """
    l2 = copy.deepcopy(nested)
    return l2
    

def shares_inner_objects(original: list, duplicate: list) -> bool:
    """
    `original` and `duplicate` are lists of equal length. Return
    True if, at every position, the two lists hold the exact
    same object (identity, `is`). Return False if any position
    holds different objects. Two empty lists give True.
    """
    for i in range(len(original)) :
        if not original[i] is duplicate[i] :
            return False
    return True


def add_row_safely(matrix: list, row: list) -> list:
    """
    `matrix` is a list of lists. Return a NEW matrix that
    contains independent copies of every row of `matrix` (as
    they were) followed by an independent copy of `row`.
    Neither `matrix` nor `row` (nor any row inside `matrix`)
    may be modified or shared with the returned matrix.
    """
    new_matrix = []
    for i in matrix :
        new_matrix.append(i.copy())
    new_matrix.append(row.copy())
    return new_matrix

def make_grid(rows: int, cols: int, fill) -> list:
    """
    Return a NEW list of `rows` lists, each containing `cols`
    copies of `fill`. Every row must be a separate list object,
    so mutating one row never changes another. If rows or cols
    is 0 (or negative), return the matching empty structure
    (rows <= 0 -> []; cols <= 0 -> a list of empty rows).
    Use a comprehension.

    Example: make_grid(2, 3, 0) -> [[0, 0, 0], [0, 0, 0]]
    """
    lst2 = [[fill] * cols for _ in range(rows)]
    return lst2
        

def rows_are_independent(grid: list) -> bool:
    """
    Return True if every row of `grid` (a list of lists) is a
    distinct object, i.e. no two rows have the same id().
    A grid with 0 or 1 rows returns True.
    """
    if len(grid) <= 1 :
        return True
    for i in range(len(grid)) :
        for j in range(i+1,len(grid)) :
            if grid[i] is grid[j] :
                return False
    return True


def transpose(matrix: list) -> list:
    """
    `matrix` is a non-empty rectangular list of lists. Return
    a NEW matrix in which rows and columns are swapped. The
    input must not be modified, and the result's rows must be
    new list objects.

    Example: transpose([[1, 2, 3], [4, 5, 6]])
             -> [[1, 4], [2, 5], [3, 6]]
    """
    rows = len(matrix)
    cols = len(matrix[0])
    new_matrix = [[0] * rows for _ in range(cols)]
    for i in range(rows) :
        for j in range(cols) :
            new_matrix[j][i] = matrix[i][j]
    return new_matrix
