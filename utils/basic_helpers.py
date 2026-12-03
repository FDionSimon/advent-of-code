def basic_text(result_one, result_two):
    print('-------------------')
    print('Part One')
    print(result_one)
    print('-------------------')
    print('Part Two')
    print(result_two)
    print('-------------------')

def make_array_from_list(input_list):
    return [list(line) for line in input_list]

def parse_file(input_file):
    with open(input_file, 'r') as file:
        input_list = file.read().split('\n')
        input_list = input_list[:-1]
        file.close()
    return input_list
