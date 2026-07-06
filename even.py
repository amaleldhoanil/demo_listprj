def count():
    count = 0
    for num in list:
        if num % 2 == 0:
            count += 1
    return count
list = [1, 2, 3, 4, 5, 6]
even_count = count()
print(" even numbers in the list is:", even_count)