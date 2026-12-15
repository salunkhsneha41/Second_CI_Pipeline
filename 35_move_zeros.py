def move_zeros(numbers):
    non_zero = [num for num in numbers if num != 0]
    zeros = [0] * (len(numbers) - len(non_zero))
    return non_zero + zeros