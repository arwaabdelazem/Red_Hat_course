def filter_positive(nums):
    result = []
    for n in nums:
        if n > 0:
            result.append(n) 
    return result

original = [-3, 0, 4, 7, -1, 9]
print(filter_positive(original))
    