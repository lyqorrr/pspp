def Remove(duplicate):
    list = []
    for num in duplicate:
        if num not in list:
            list.append(num)
    return list


duplicate_list = [2, 4, 6, 8, 0, 6, 4, 20, 0, 8]
print(Remove(duplicate_list))
