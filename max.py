def find_max(list):

    list.sort()
    max = list[0]
    for i in list:
        if i > max:
            max = i
    return max

    


list = [99, 7, 2, 9, 4]
value = find_max(list)
print(f"The maximum value is: {value}")    