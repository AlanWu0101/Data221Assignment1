'''
Question 5: Circle Area Comparison with Validation
Takes the radii of two circles and calculate the size of the circle,returns the percentage of the larger circle’s area that can be covered by the smaller circle.
'''
import math

def circle_area_coverage(radius_of_circle1,radius_of_circle2):

    # check if the input value is positive integer.
    if radius_of_circle1 % 1 != 0 or radius_of_circle1 <= 0:
        return f"error:the radius of the first circle {radius_of_circle1} is not a positive integer."

    if radius_of_circle2 % 1 != 0 or radius_of_circle2 <= 0:
        return f"error:the radius of the first circle {radius_of_circle2} is not a positive integer."

    # Calculate the size of tow circle.
    area_circle1 = math.pi * radius_of_circle1 ** 2
    area_circle2 = math.pi * radius_of_circle2 ** 2

    # compare the size of two circle
    larger_area = max(area_circle1,area_circle2)
    smaller_arae = min(area_circle1,area_circle2)

    # calculate the percentage
    coverage_percentage = (smaller_arae / larger_area) * 100

    # find out which circle is larger
    if area_circle1 > area_circle2:
        larger_circle = "circle 1"
        smaller_circle = "circle 2"
    elif area_circle2 > area_circle1:
        larger_circle = "circle 1"
        smaller_circle = "circle 2"
    else:
        larger_circle = "two circles has equal size."
        smaller_circle = "two circles has equal size."

    return coverage_percentage

test_cases = [
        (5, 3),     # normal condition
        (10, 10),   # same radius
        (0, 5),     # invalid radius case 1
        (5, -2),    # invalid radius case 2
        (3.5, 4),   # invalid radius case 3
    ]

for pair in test_cases:
    radius1 = pair[0]
    radius2 = pair[1]
    result = circle_area_coverage(radius1,radius2)
    print(result)