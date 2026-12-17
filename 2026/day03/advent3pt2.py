from advent3pt1 import get_input, count_squares, find_square as find_default_square

def find_square02(array: list, ind: list, tries: int) -> bool:
    '''Return True/False based on if a square can be found, starting from a top/left corner. Allows for rotations'''
    i, j = ind
    tracker = [i, j]
    checker = tries

    while True:
        tracker[1] += 1
        try:
            if array[tracker[0]][tracker[1]] == "#":
                checker -= 1
                if checker == 0:
                    break
                else: continue
        except IndexError:
            tracker[0] += 1
            tracker[1] = 0
            try:
                array[tracker[0]][tracker[1]]
            except IndexError:
                return False

    if tracker[0] == i: # use pt 1 solution
        if find_default_square(array, ind, tries):
            return True
    elif tracker[1] < j: # rotate counter-clockwise
        if find_square_counter_clockwise(array, ind, tracker):
            return True
    else: # rotate clockwise
        if find_square_clockwise(array, ind, tracker):
            return True

    return False

def find_square_clockwise(array: list, point_one: list, point_two: list) -> bool:
    '''Helper function to check for clockwise rotated squares'''
    ''' angled - clockwise
    [0, 1] %5 rot = [1, 3]
    [1, 4] pos = [1, 4]
    [4, 3] pos = [pos[0] + rot[1], pos[1] - rot[0]]
    [3. 0] pos = [pos[0] - rot[0], pos[1] - rot[1]]
    '''
    i, j = point_one
    tracker = point_two
    rot = [point_two[0] - i, point_two[1] - j]

    try:
        tracker = [tracker[0] + rot[1], tracker[1] - rot[0]]
        if array[tracker[0]][tracker[1]] == "#":
            tracker = [tracker[0] - rot[0], tracker[1] - rot[1]]
            if array[tracker[0]][tracker[1]]:
                return True
    except IndexError:
        return False

    return False

def find_square_counter_clockwise(array: list, point_one: list, point_two: list) -> bool:
    '''Helper function to check for counter-clockwise rotated squares'''
    ''' angled - counter-clockwise
    [0, 3] %7 rot = [2, 4]
    [2, 0] pos = [2, 0]
    [6, 2] pos = [pos[0] + rot[1], pos[1] + rot[0]]
    [4, 5] pos = [pos[0] - rot[0], pos[1] + rot[1]]
    '''
    ''' diamond - counter-clockwise
    [0, 2] %5 rot = [2, 3]
    [2, 0] pos = [2, 0]
    [4, 2] pos = [pos[0] + rot[1], pos[1] + rot[0]]
    [2, 4] pos = [pos[0] - rot[0], pos[1] + rot[1]]
    '''
    i, j = point_one
    tracker = point_two
    rot = [point_two[0] - i, point_two[1] - j]

    try:
        tracker = [tracker[0] + rot[1], tracker[1] + rot[0]]
        if array[tracker[0]][tracker[1]] == "#":
            tracker = [tracker[0] - rot[0], tracker[1] + rot[1]]
            if array[tracker[0]][tracker[1]]:
                return True
    except IndexError:
        return False

    return False

def start(file_name: str) -> int:
    '''Take in a txt file and output the number of squares present'''
    return count_squares(get_input(file_name), find_square02)


#########
# Start #
#########
if __name__ == "__main__":
    print(start("advent3.txt"))
