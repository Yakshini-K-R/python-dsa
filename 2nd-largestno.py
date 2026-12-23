def second_largest(numbers):
    unique = list(set(numbers))

    if len(unique) < 2:
        return None

    unique.sort()

    return unique[-2]


numbers = [4, 7, 2, 7, 5]

print("Second largest number:", second_largest(numbers))