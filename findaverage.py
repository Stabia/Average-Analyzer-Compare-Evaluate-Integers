def findaverage(num1, num2, num3):
    """
    This function averages three integers, rounding the result to three decimal places.

    Parameters:
    num1 (int): First number
    num2 (int): Second number
    num3 (int): Third number

    Returns:
    float: The average of the three integers, rounded to three decimal places.
    """
    total = sum([num1, num2, num3])
    average = total / 3
    return round(average, 3) 
