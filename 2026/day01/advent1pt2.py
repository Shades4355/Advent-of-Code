from advent1pt1 import get_input, parse_input

def find_min_3(input_dict:dict):
    '''returns the multiplication of the bottom 3 values in the dictionary'''
    array = []

    for key, value in input_dict.items():
        array.append([key, value])

    array.sort(key=lambda x: x[1])

    return int(array[0][0]) * int(array[1][0]) * int(array[2][0])

def start(file_name:str):
    return find_min_3(parse_input(get_input(file_name)))


#########
# start #
#########
if __name__ == "__main__":
    print(start("advent1.txt"))
