def longest_increasing_run(numbers):
    if not numbers:
        return 0

    best = 1
    current = 1

    for i in range(1, len(numbers)):
        if numbers[i] > numbers[i - 1]:
            current += 1
            if current > best:
                best = current
        else:
            current = 1

    return best


assert longest_increasing_run([1, 3, 2, 4, 6, 0]) == 3
assert longest_increasing_run([1, 2, 2, 3]) == 2
assert longest_increasing_run([5, 4, 3]) == 1
assert longest_increasing_run([-4, -2, 0, 3]) == 4
assert longest_increasing_run([7]) == 1
assert longest_increasing_run([]) == 0