numbers = [2, -93, -73, -14, None, 8, -88, 34, -61, -86,
           -3, -74, -34, -50, -26, -30, -18, 47, 40, -36]

missing_index = numbers.index(None)
# По условию пропуск учитывается в количестве элементов.
numbers[missing_index] = 0
numbers[missing_index] = sum(numbers) / len(numbers)

print("Измененный список:", numbers)
