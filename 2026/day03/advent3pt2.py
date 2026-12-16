from advent3pt1 import get_input, count_squares, find_square as find_default_square

def find_square(array: list, ind: list, tries: int) -> bool:
    '''Return True/False based on if a square can be found, starting from a top/left corner. Allows for rotations'''
    i, j = ind
    tracker = [i, j]
    count = 0

    while True:
        tracker[1] += 1
        try:
            if array[tracker[0]][tracker[1]] == "#":
                break
        except IndexError:
            try:
                tracker[0] += 1
                tracker[1] = 0
            except IndexError:
                return False

    if tracker[0] == i:
        while tries > 0:
            if find_default_square(array, [i, j], tries):
                count += 1
            tries -= 1
    else:
        try:
            if array[][] == "#":
                if array[][] == "#":
                    return True
        except IndexError:
            return False

    ''' angled
    [0, 1]
    [1, 4]
    [3. 0]
    [4, 3]
    '''
    ''' square
    [0, 0]
    [0, 4]
    [4, 0]
    [4, 4]
    '''
    ''' diamond
    [0, 2]
    [2, 0]
    [2, 4]
    [4, 2]
    '''

    return False

def start(file_name: str) -> int:
    '''Take in a txt file and output the number of squares present'''
    return count_squares(get_input(file_name), find_square)


#########
# Start #
#########
if __name__ == "__main__":
    print(start("advent3.txt"))
