import math

def calculate_circumference(radius):
    """
    Calculates the circumference of a circle given its radius.

    Args:
        radius (float or int): The radius of the circle. Must be a non-negative value.

    Returns:
        float: The calculated circumference of the circle.
               Returns None if the radius is negative.
    """
    if radius < 0:
        print("Error: Radius cannot be negative.")
        return None
    
    circumference = 2 * math.pi * radius
    return circumference

if __name__ == "__main__":
    # Example usage
    try:
        user_radius = float(input("Enter the radius of the circle: "))
        
        circumference_result = calculate_circumference(user_radius)
        
        if circumference_result is not None:
            print(f"The circumference of the circle with radius {user_radius} is: {circumference_result:.2f}")
    except ValueError:
        print("Invalid input. Please enter a numerical value for the radius.")