from advent2pt1 import get_code, run_bot

def rearrange_directions(directions:list):
    array = []
    for dir in directions:
        if dir == "r":
            array.append(["r", 0])
        elif dir == "o":
            array.append(["o", 1])
        elif dir == "y":
            array.append(["y", 2])
        elif dir == "g":
            array.append(["g", 3])
        elif dir == "b":
            array.append(["b", 4])
        elif dir == "v":
            array.append(["v", 5])

    if len(array) > 0:
        array.sort(key=lambda x: x[1])

        dir_pos = 0
        array2 = [array.pop(0)]

        while len(array) > 0:
            for i in range(len(array) - 1, -1, -1):
                if array[i][1] == dir_pos:
                    array2.append(array.pop(i))
            dir_pos = (dir_pos - 1) % 6

        return [x for x, _ in array2]

    return []

def start(file_name:str):
    return run_bot(rearrange_directions(get_code(file_name)))


#########
# start #
#########
if __name__ == "__main__":
    print(start("advent2.txt"))