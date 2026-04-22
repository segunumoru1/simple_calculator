"""
Utility function for the calculator package.
"""

def is_valid_number(value):
    """Check if the input value is a valid number."""
    try:
        float(value)
        return True
    except ValueError:
        return False
    
def is_even(number):
    """Check if the input number is even."""
    return number % 2 == 0