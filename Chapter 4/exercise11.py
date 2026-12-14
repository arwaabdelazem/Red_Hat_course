def common_elements(list1, list2):
    common = []
    for item in list1:
        if item in list2 and item not in common:
            common.append(item)
    return common


a = [1, 2, 3, 4, 2]
b = [3, 4, 5, 2]
print(common_elements(a, b))
