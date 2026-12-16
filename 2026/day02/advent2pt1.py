def get_code(file_name:str):
    '''returns a list of strings from the input file'''
    array = []
    file = open(file_name, "r")

    for line in file:
        for char in line:
            array.append(char)

    file.close()

    return array

def run_bot(directions:list):
    '''return total distance the bot travels'''
    path = ["r", "o", "y", "g", "b", "v"]
    bot_pos = "r"
    bot_traveled = 0

    '''for each direction, move the bot and add to the total distance traveled'''
    for direction in directions:
        bot_traveled += 1
        while True:
            if path[bot_traveled % 6] == direction:
                break
            else: bot_traveled += 1

    return bot_traveled

def start(file_name:str):
    return run_bot(get_code(file_name))


#########
# start #
#########
if __name__ == "__main__":
    print(start("advent2.txt"))
