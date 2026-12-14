def find_nth_occurrence(a_list, target, occurrence_num):
    if occurrence_num <= 0:
        raise ValueError("Occurrence not found")

    seen = 0
    for i in range(len(a_list)):
        if a_list[i] == target:
            seen += 1
            if seen == occurrence_num:
                return i

    raise ValueError("Occurrence not found")


nums = [10, 20, 10, 30, 10, 40]
print(find_nth_occurrence(nums, 10, 2))
