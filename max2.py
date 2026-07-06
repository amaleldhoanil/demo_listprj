def bubble_sort(lst):
    n = len(lst)

    for i in range(n):
        for j in range(0, n - i - 1):
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]

    return lst


def find_max(lst):
    sorted_list = bubble_sort(lst)
    return sorted_list[-1]   


list1 = [99, 7, 2, 9, 4]

value = find_max(list1)

print("Sorted list:", list1)
print("The maximum value is:", value)