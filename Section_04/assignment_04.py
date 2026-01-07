# Assignment 4

"""
Given a non-empty string like "Code" return a string like "CCoCodCode".

grow_string('Code') → 'CCoCodCode'
grow_string('abc') → 'aababc'
grow_string('ab') → 'aab'

"""

# Your Code Below:

def string_stretcher(str):
    emp_str = ''
    for i in range(len(str)):
        emp_str = emp_str + str[0:i+1]

    return emp_str


print(string_stretcher('Code'))
























#
# def grow_string(word):
#     result = ''
#     for i in range(len(word)):
#         result = result + word[0:i+1]
#
#     return result
#
# print(grow_string('Code'))
#
#
#
# string = 'Code'
# print(string[0:1])

































# Solution:

# def grow_string(str):
#   result = ""
#   # On each iteration, add the substring of the chars 0..i
#   for i in range(len(str)):
#     result = result + str[:i+1]
#   return result

