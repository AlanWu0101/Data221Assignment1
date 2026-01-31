# Yiming Wu 30252683

'''
Question 1: Controled Mutiplication Loop
Calculate the product of consecutive integers starting from 1 until the product first
becomes greater than a given threshold value.
'''
def controled_mutiplication_loop():

    # set the threshold value
    threshold = 100

    # initialize the product and current number
    product = 1
    current_number = 1

    while product <= threshold:
        current_number += 1
        product *= current_number

    # return the outcome
    return (f"The final product is {product}. "
            f"The integer that caused the product to exceed the threshold is {current_number}. ")

print(controled_mutiplication_loop())




