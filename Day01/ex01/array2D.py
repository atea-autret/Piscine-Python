import numpy as np


def checking_format(row: list) -> None:
    """Check that a row is a list containing only valid numbers."""
    if not isinstance(row, list):
        raise TypeError("family doesn't contain list")
    for x in row:
        if type(x) is not int and not isinstance(x, float):
            raise TypeError("at least one of the inputs isn't filled"
                            " with int or float.")
        elif not np.isfinite(x):
            raise ValueError("value in list can't be inf or nan.")


def slice_me(family: list, start: int, end: int) -> list:
    """Print the shape of a 2D array and return a slice of it"""
    try:
        if not isinstance(family, list):
            raise TypeError("the input is not a list.")
        if not family:
            raise ValueError("the input is empty.")
        if type(start) is not int or type(end) is not int:
            raise TypeError("start and end must be an ints.")
        for row in family:
            checking_format(row)
        len_row = len(family[0])
        for row in family:
            if len_row != len(row):
                raise ValueError("all the row don't have the same length")
    except (TypeError, ValueError) as e:
        print(f"Error : {e}")
        return []
    array = np.array(family)
    print(f"My shape is : {array.shape}")
    arr_2 = array[start: end]
    print(f"My new shape is : {arr_2.shape}")
    return arr_2.tolist()
