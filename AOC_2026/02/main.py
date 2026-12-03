import utils.basic_helpers as bh

def main():
    bh.basic_text(route('input.txt', 1), route('input.txt', 2))

#### START ####

def part_one(program, pattern):
    positions = {char: i for i, char in enumerate(pattern)}
    current = 0
    total_steps = 0
    for step in program.strip():
        target = positions[step]
        if current == target:
            steps = len(pattern)
        else:
            steps = (target - current) % len(pattern)
        total_steps += steps
        current = target
    return total_steps

def part_two(program, pattern):
    positions = {char: i or len(pattern) for i, char in enumerate(pattern)}
    sorted_program = "".join(sorted(program, key=positions.get, reverse=True))
    current = 6
    total_steps = 0
    for step in sorted_program.strip():
        target = positions[step]
        print("Target: ", target)
        if current == target:
            steps = len(pattern)
        else:
            steps = (target - current) % len(pattern)
        print("Steps: ", steps)
        total_steps += steps
        print("Total: ", total_steps)
        current = target
        print("Current: ", current)
    return total_steps

#### END ####

def route(input_file, part):
    input_list = bh.parse_file(input_file)
    pattern = "roygbv"
    result = 0
    if part == 1:
        result = part_one(input_list[0], pattern)
    if part == 2:
        result = part_two(input_list[0], pattern)
    return result

if __name__ == '__main__':
    main()
