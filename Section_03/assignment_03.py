# Assignment 3:
"""
Create a function called multi_merge that takes a list and a string
as arguments.

The function is supposed to return a merged list
containing the original list argument as well as each of the words that are in
the string argument in addition to each of the characters in the string
argument as individual elements in the list.

"""
# Your Code Below:

def multi_merge(my_list, my_string):
    word_list = list(my_string.split())
    char_list = []
    for letter in my_string:
        char_list.append(letter)
    result = my_list + word_list + char_list
    print(result)

multi_merge([1,2,3], "This is Farid")




















#
# def multi_merge(lis, str):
#     return list(lis + str.split() + list(str))
#
# print(multi_merge([1,2,3], ('hello there')))
#
#
#




































# Solution:

# def multi_merge(list_a, str):
#     return list_a + str.split() + list(str)
#
# print(multi_merge([1,2,3,4], "Hello My name is imtiaz"))
