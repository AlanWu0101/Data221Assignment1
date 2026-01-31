'''
Question 7: Time Conversion Function
Convert seconds since midnight to hours, minutes, seconds, and AM/PM format
'''

def seconds_to_time(seconds):
    '''
    Convert seconds since midnight to time format

    Parameters:
        seconds: Number of seconds since midnight

    Returns:
        Formatted time string, or error message
    '''
    # Validate input
    if not isinstance(seconds, (int, float)):
        return "Error: Input must be a number"

    if seconds < 0:
        return "Error: Seconds cannot be negative"

    if seconds >= 24 * 60 * 60:  # More than seconds in a day
        return "Error: Seconds cannot exceed total seconds in a day (86400)"

    # Calculate total hours, minutes, and remaining seconds
    total_seconds = int(seconds)
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds_remainder = total_seconds % 60

    # Determine AM/PM
    if hours < 12:
        period = "AM"
        display_hours = hours if hours != 0 else 12  # 0:00 displays as 12 AM
    else:
        period = "PM"
        display_hours = hours - 12 if hours > 12 else 12  # 12:00 displays as 12 PM

    # Format minutes and seconds as two digits
    formatted_minutes = f"{minutes:02d}"
    formatted_seconds = f"{seconds_remainder:02d}"

    # Return formatted string
    return f"{display_hours}:{formatted_minutes}:{formatted_seconds} {period}"


# Example usage
if __name__ == "__main__":
    # Test cases
    test_seconds = [0, 3600, 3661, 43200, 45296, 86399, -5, 100000, "abc"]

    print("Time Conversion Test:")
    print("-" * 40)

    for seconds in test_seconds:
        print(f"Input: {seconds} seconds")
        result = seconds_to_time(seconds)
        print(f"Result: {result}")
        print("-" * 40)

    # Interactive test
    try:
        user_input = input("\nEnter seconds to convert (press Enter to skip): ")
        if user_input.strip():
            seconds_input = float(user_input)
            result = seconds_to_time(seconds_input)
            print(f"\n{seconds_input} seconds = {result}")
    except ValueError:
        print("Invalid input, please enter a number")