'''
Question 6: Distribution Analysis
Calculate the percentage distribution of each unique value in a list
'''


def distribution_analysis(numbers):
    '''
    Analyze the distribution of numbers in a list

    Parameters:
        numbers: List of numbers

    Returns:
        Dictionary sorted by keys, containing each unique value and its percentage distribution
    '''
    # Get the length of the list
    total_count = len(numbers)

    # Create an empty dictionary to store results
    distribution_dict = {}

    # Sort the list to ensure ordered results
    sorted_numbers = sorted(numbers)

    # Get unique values (already sorted)
    unique_values = sorted(set(sorted_numbers))

    # Calculate percentage for each unique value
    for value in unique_values:
        # Count elements less than or equal to the current value
        count_less_equal = sum(1 for num in sorted_numbers if num <= value)

        # Calculate percentage
        percentage = (count_less_equal / total_count) * 100

        # Add to result dictionary
        distribution_dict[value] = percentage

    return distribution_dict


# Example usage
if __name__ == "__main__":
    # Test data
    test_numbers = [3, 1, 2, 3, 4, 2]

    print("Input number list:", test_numbers)
    print("Sorted list:", sorted(test_numbers))

    # Call the function
    result = distribution_analysis(test_numbers)

    print("\nDistribution Analysis Results:")
    print("-" * 30)
    print("Value | Percentage")
    print("-" * 30)
    for value, percentage in result.items():
        print(f"{value}    | {percentage:.2f}%")

    # Verify results
    print("\nVerification:")
    for value, percentage in result.items():
        count_less_equal = sum(1 for num in test_numbers if num <= value)
        print(f"Value {value}: {count_less_equal}/{len(test_numbers)} elements ≤ {value} = {percentage:.2f}%")