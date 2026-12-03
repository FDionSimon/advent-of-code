import utils.basic_helpers as bh
import math

def main():
    bh.basic_text(route('input.txt', 1), route('input.txt', 2))

#### START ####

def part_one(input_array):
    operators = {
        '+': lambda args: sum(args),
        '*': lambda args: math.prod(args),
    }

    max_col = len(input_array[0])
    col = 0
    result = 0
    num_list = []
    while col < max_col:
        for row in range(len(input_array) - 1):
            num_list.append(int(input_array[row][col]))
        op = input_array[-1][col]
        if op not in operators:
            raise ValueError(f"Unknown operator: {op}")

        single_result = operators[op](num_list)
        num_list = []
        col += 1
        result += single_result
    return result

def part_two(input_array):
    operators = {
        '+': lambda args: sum(args),
        '*': lambda args: math.prod(args),
    }

    # max_col = len(input_array[0])
    col = 0
    result = 0
    num_list = []
    # while col < max_col:
    #     for row in range(len(input_array) - 1):
    #         num_list.append(input_array[row][col])
    #     op = input_array[-1][col]
    #     if op not in operators:
    #         raise ValueError(f"Unknown operator: {op}")
    #
    #     num_array = make_array_from_list(num_list)
    #     separate_nums = [[list(item) for item in row] for row in num_array]
    #
    #     print(separate_nums)
    #     single_result = operators[op](num_list)
    #     num_list = []
    #     col += 1
    #     # result += single_result
    return result

def make_array_from_list(input_list):
    input_array = []
    for item in input_list:
        input_array.append(item.split())
    return input_array

def parse_file_as_array(input_file):
    with open(input_file, 'r') as file:
        lines = file.read().split('\n')[:-1]
        columns = [line.split() for line in lines]
        if not columns:
            input_array = []
        else:
            num_cols = len(columns[0])
            max_length  = [max(len(row[idx]) for row in columns) for idx in range(num_cols)]

            input_array = []
            for row in columns:
                padded_row = []
                for idx, cell in enumerate(row):
                    if idx < num_cols // 2:
                        padded = cell.rjust(max_length[idx], 'x')
                    else:
                        padded = cell.ljust(max_length[idx], 'x')
                    padded_row.extend([char for char in padded])
                input_array.append(padded_row)
            print(input_array)
    # return input_array

def parse_file(input_file):
    with open(input_file, 'r') as file:
        input_list = file.read().split('\n')
        input_list = input_list[:-1]
    return input_list

#### END ####

def route(input_file, part):
    result = 0
    if part == 1:
        input_list = parse_file(input_file)
        input_array = make_array_from_list(input_list)
        result = part_one(input_array)
    if part == 2:
        input_array = parse_file_as_array(input_file)
        result = part_two(input_array)
    return result

if __name__ == '__main__':
    main()
