def get_input(file_name:str):
    '''returns a list of strings from the input file'''
    array = []
    file = open(file_name, "r")

    for line in file:
        array.append(line.strip())

    file.close()

    return array

def parse_input(input_list:list):
    '''convert the list into a dictionary of "num": count'''
    dict = {}

    for num in input_list:
        if num in dict:
            dict[num] += 1
        else:
            dict[num] = 1

    return dict

def find_max_3(input_dict:dict):
    '''returns the multiplication of the top 3 values in the dictionary'''
    array = []

    for key, value in input_dict.items():
        array.append([key, value])

    array.sort(key=lambda x: x[1], reverse=True)

    return int(array[0][0]) * int(array[1][0]) * int(array[2][0])

def start(file_name:str):
    return find_max_3(parse_input(get_input(file_name)))


#########
# start #
#########
if __name__ == "__main__":
    print(start("advent1.txt"))
