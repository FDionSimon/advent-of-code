import utils.basic_helpers as bh

def main():
    bh.basic_text(route('input.txt', 1), route('input.txt', 2))

#### START ####

def part_one(input_array):
    new_array = []
    for row in input_array:
        for col in row:
            if col == 'S':
                new_array.append(row)


    return result

def part_two(input_list):
    result = input_list
    return result

#### END ####

def route(input_file, part):
    input_list = bh.parse_file(input_file)
    input_array = input_list
    result = 0
    if part == 1:
        result = part_one(input_array)
    if part == 2:
        result = part_two(input_array)
    return result

if __name__ == '__main__':
    main()
