def sum_list(num):
    
    sum = 0
    for i in num:
        if isinstance(i, list):
            sum += sum_list(i)
        else:
            sum += i
    return sum

list = [1, 2, 3, 4, 5,[5,7]]
f_sum=sum_list(list)
print(f"The sum of the list is: {f_sum}")

# demo