
'''
Question 3: Safe Function Application
Computes x**y with given (x,y) and store the outcome.
'''
def safe_power_application(pairs_list):

    # create a list to store result
    valid_results = []

    for pairs in pairs_list:
        base = pairs[0]
        exponent = pairs[1]

        # check if the exponent is negative
        if exponent >= 0:
            result = base ** exponent
            valid_results.append(result)

    return valid_results

pairs = [[5, 2], [3, -1], [4, 3], [2, 0]]
result = safe_power_application(pairs)
print(result)
