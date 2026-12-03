from collections import Counter
import math, heapq
import utils.basic_helpers as bh

def main():
    bh.basic_text(route('input.txt', 1), route('input.txt', 2))

#### START ####

def part_one(c):
    top_three = [number for number, count in c.most_common(3)]
    result = math.prod(top_three)
    return result

def part_two(c):
    least_three = [number for number, count in heapq.nsmallest(3, c.items(), key=lambda item: item[1])]
    result = math.prod(least_three)
    return result

#### END ####

def route(input_file, part):
    c = Counter()
    with open(input_file, 'r') as file:
           for number in file:
               c[int(number.strip())] += 1
    result = 0
    if part == 1:
        result = part_one(c)
    if part == 2:
        result = part_two(c)
    return result

if __name__ == '__main__':
    main()
