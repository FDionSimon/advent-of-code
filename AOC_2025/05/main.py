import utils.basic_helpers as bh

def main():
    bh.basic_text(route('input.txt', 1), route('input.txt', 2))

#### START ####

def part_one(fresh_id_ranges, ingredient_ids):
    result = 0
    for num in ingredient_ids:
        for val in fresh_id_ranges:
            if val[0] <= num <= val[1]:
                result +=1
                break
    return result

def part_two(fresh_id_ranges):
    sorted_ranges = sorted(fresh_id_ranges)
    merged_ranges = []
    for start, end in sorted_ranges:
        if merged_ranges and start <= merged_ranges[-1][1] + 1:
            merged_ranges[-1][1] = max(merged_ranges[-1][1], end)
        else:
            merged_ranges.append([start, end])

    result =  sum(end - start + 1 for start, end in merged_ranges)
    return result

def parse_id_ranges(range_list):
    range_array = []
    for item in range_list.split('\n'):
        range_parts = item.split('-')
        range_int = [int(range_parts[0]), int(range_parts[1])]
        range_array.append(range_int)
    return range_array

def parse_ids(id_list):
    id_array = []
    id_list = id_list[:-1]
    for id_str in id_list.split('\n'):
        id_int = int(id_str)
        id_array.append(id_int)
    return id_array

def parse_file(input_file):
    with open(input_file, 'r') as file:
        fresh_id_ranges, ingredient_ids = file.read().split('\n\n')
        file.close()
    return fresh_id_ranges, ingredient_ids

#### END ####

def route(input_file, part):
    fresh_id_ranges, ingredient_ids = parse_file(input_file)
    fresh_id_ranges = parse_id_ranges(fresh_id_ranges)
    ingredient_ids = parse_ids(ingredient_ids)
    result = 0
    if part == 1:
        result = part_one(fresh_id_ranges, ingredient_ids)
    if part == 2:
        result = part_two(fresh_id_ranges)
    return result

if __name__ == '__main__':
    main()
