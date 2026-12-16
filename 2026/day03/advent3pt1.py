def get_input(file_name: str) -> list:
    '''Reads the input file and returns a 2D array of characters.'''
    file = open(file_name, "r")
    array = []

    for i, line in enumerate(file):
        array.append([])
        for char in line.strip():
            array[i].append(char)

    file.close()

    return array

def count_squares(array: list, func: function) -> int:
    '''Counts the number of unique squares that can be made from a given 2D array of characters. A square is defined as a set of four "#" characters that form the corners of a square.
    Pass in a function that takes in an array, a list of 2 indices, and an int to check if a square is present'''
    count = 0

    for i, line in enumerate(array):
        for j, char in enumerate(line):
            if char == "#":
                tries = 1 # tracks number of attempts to find a square starting from the current index
                while tries + j < len(line):
                    if func(array, [i, j], tries):
                        count += 1
                    tries += 1

    return count

def find_square(array: list, ind: list, tries: int) -> bool:
    '''Returns True if a unique square can be made from a given top-left corner; returns False otherwise'''
    i, j = ind
    tracker = 0
    checker = tries

    while True:
        tracker += 1

        try:
            if array[i][j + tracker] == "#":
                checker -= 1
                if checker == 0:
                    break
                else: continue
        except IndexError:
            return False

    try:
        if array[i + tracker][j] == "#":
            if array[i + tracker][j + tracker] == "#":
                return True
    except IndexError:
        return False

    return False

def start(file_name: str) -> int:
    '''Take in a txt file and output the number of squares present'''
    return count_squares(get_input(file_name), find_square)


#########
# Start #
#########
if __name__ == "__main__":
    print(start("advent3.txt"))
