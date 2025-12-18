# Assignment 2:
"""
    create a function called separate() that accepts a string as an argument
    and returns a list containing each of the characters of
    the string separated as individual items in the list.

    Make sure to test the function.
"""
# Your Code Below:

import sys
import time
import re

def seperate(my_string):
    my_list = []
    for letter in my_string:
        my_list.append(letter)
    return my_list

result = seperate("Farid")
print(result)






# try:
#     import getpass
# except ImportError:
#     getpass = None
#
# def secret_input(prompt: str) -> str:
#     """
#     Try to read a password without echoing. If not supported in this environment,
#     fall back to visible input with a warning.
#     """
#

#
#

































# Solution Below:

# def separate(str):
#     return list(str)
#
# print(separate("hello there"))