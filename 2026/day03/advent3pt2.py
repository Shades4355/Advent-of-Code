from advent3pt1 import get_input, find_square as find_default_square


def count_squares02(array: list) -> int:
    '''Counts the number of unique squares that can be made from a given 2D array of characters. A square is defined as a set of four "#" characters that form the corners of a square.
    Pass in a list of 2 indices, and outputs an int'''
    count = 0

    for i, line in enumerate(array):
        for j, char in enumerate(line):
            if char == "#":
                tries = 1 # tracks number of attempts to find a square starting from the current index
                found = []
                i_inc = 0
                while i_inc + i < len(array):
                    j_inc = 1
                    while j + j_inc < len(line):
                        if array[i][j + j_inc] == "#":
                            true_false, point = find_square02(array, [i, j], tries, found)
                            if true_false:
                                count += 1
                                found.append(point)
                            tries += 1
                            j_inc += 1
                        else: j_inc += 1
                    i_inc += 1

    return count

def find_square02(array: list, ind: list, tries: int, found: list) -> list:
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
                    if not tracker in found:
                        break
                    return [False, None]
                else: continue
        except IndexError:
            tracker[0] += 1
            tracker[1] = 0
            try:
                array[tracker[0]][tracker[1]]
            except IndexError:
                return [False, None]

    if tracker[0] == i: # use pt 1 solution
        return [find_default_square(array, ind, tries), tracker]
    elif tracker[1] < j: # rotate counter-clockwise
        return [find_square_counter_clockwise(array, ind, tracker), tracker]
    else: # rotate clockwise
        return [find_square_clockwise(array, ind, tracker), tracker]

def find_square_clockwise(array: list, point_one: list, point_two: list) -> bool:
    '''Helper function to check for clockwise rotated squares'''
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
    return count_squares02(get_input(file_name))


#########
# Start #
#########
if __name__ == "__main__":
    print(start("advent3.txt"))
