# 2 (10 marks) List Built-in Data Structure
#     The code must be written in the provided file question_2.py.
#     Write a function common_values(lst1, lst2) which returns the set of values that are
#     present in both lists lst1 and lst2. If there are no common values, the function should return
#     an empty list. In addition, the returned list should not contain any duplicates. Note also the order
#     of the elements in the returned list does not matter.
#     For example:
#         >>> common_values([1,1,2,3,4,5,6], [9,3,1,7,5,1])
#         [1,3,5]
#         >>> common_values([2, 4, 6, 8], [1, 3, 5, 7, 9])
#         []

def common_values(lst1:list, lst2:list) -> list:
    seen = set(lst2)
    added = set()
    result = []

    for el in lst1:
        if el in seen and el not in added:
            result.append(el)
            added.add(el)

    return result

print(common_values([1,1,2,3,4,5,6], [9,3,1,7,5,1]))
print(common_values([2, 4, 6, 8], [1, 3, 5, 7, 9]))