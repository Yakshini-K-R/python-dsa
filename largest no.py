numbers = [10, 35, 15, 40, 30]

largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("Largest number is:", largest)