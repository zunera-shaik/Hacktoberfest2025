def find_two_sum(numbers, target_value):
    index_map = {}
    for index, number in enumerate(numbers):
        difference = target_value - number
        if difference in index_map:
            return [index_map[difference], index]
        index_map[number] = index
    return []

if __name__ == "__main__":
    nums = [3, 8, 12, 15]
    target = 20
    result = find_two_sum(nums, target)
    print(result)
