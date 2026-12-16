def get_code(file_name:str):
    '''returns a list of strings from the input file'''
    array = []
    file = open(file_name, "r")

    for line in file:
        for char in line:
            array.append(char)

    file.close()

    return array

def run_bot(array:list):
    '''return total distance the bot travels'''
    path = ["r", "o", "y", "g", "b", "v"]
    bot_pos = "r"
    bot_traveled = 0
    pass

def start(file_name:str):
    pass


#########
# start #
#########
if __name__ == "__main__":
    print(start())