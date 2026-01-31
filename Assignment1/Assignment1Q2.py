
'''
Question 2: Nested Dictionary from Strings
Receives a list of strings and returns a dictionary with the following structure
'''
def create_nested_dictionary(strings_list):

    # create a blank dictionary
    output_dictionary = {}

    for string in strings_list:

        # get the length of the string
        length = len(string)

        # the string is odd or even
        parity = "odd"
        if length % 2 == 0:
            parity = "even"

        # create the nested dictionary
        output_dictionary[string] = {
            "length":length,
            "parity":parity
        }

    return output_dictionary

example_string = ["data","science"]
print(create_nested_dictionary(example_string))