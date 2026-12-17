import numpy as np


def checking_format(input: list[list]) -> None:
    """Check that the input is a non-empty list of valid numbers."""
    if not isinstance(input, list):
        raise TypeError("family doesn't contain list")
    for x in input:
        if not isinstance(x, int) and not isinstance(x, float):
            raise TypeError("at least one of the inputs aren't filed"
                            " with int or float.")
        elif not np.isfinite(x):
            raise ValueError("value in list can't be inf or nan.")


def slice_me(family: list, start: int, end: int) -> list:
    try:
        if not isinstance(family, list):
            raise TypeError("the input is not a list.")
        if not family:
            raise ValueError("the input is empty.")
        # CHECK INSIDE FAM
        len_row = len(family[0])
        for row in family:
            if len_row != len(row):
                raise ValueError("all the row doesn't have the same lenght")
            checking_format(row)
    except (TypeError, ValueError) as e:
        print(f"Error : {e}")
    array = np.array(family)
    print(f"My shape is: {array.shape}")
    arr_2 = array[start: end]
    print(f"My new shape is: {arr_2.shape}")
    return arr_2
