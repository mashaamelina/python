def move_zeros(numbers):
    result = []
    zero_count = 0

    for num in numbers:
        if num != 0:
            result.append(num)
        else:
            zero_count += 1

    for i in range(zero_count):
        result.append(0)

    return result

assert move_zeros([0, 3, 0, -1, 5]) == [3, -1, 5, 0, 0]
assert move_zeros([1, 2, 3]) == [1, 2, 3]
assert move_zeros([0, 0]) == [0, 0]
assert move_zeros([-2, 0, -2, 0]) == [-2, -2, 0, 0]
assert move_zeros([]) == []

source = [0, 1, 0]
result = move_zeros(source)
assert source == [0, 1, 0]
assert result is not source