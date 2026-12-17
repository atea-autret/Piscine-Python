import numpy as np

# PERSONAL DOCUMENTATION
# IMC = poid / taille^2
# ] -inf, 18.5] => maigreur
# [18.5, 24.9] => corpulence normale
# [25.0, 29.9] => surpoids
# [30.0, +inf[ => obesite


def checking_format(input: list) -> None:
    """Check that the input is a non-empty list of valid numbers."""
    if not isinstance(input, list):
        raise TypeError("at least one of the inputs is not a list.")
    if not input:
        raise ValueError("at leat one of the inputs is empty.")
    for x in input:
        if not isinstance(x, int) and not isinstance(x, float):
            raise TypeError("at least one of the inputs aren't filed"
                            " with int or float.")
        elif x < 0 or not np.isfinite(x):
            raise ValueError("value in list can't be negative or inf or nan.")


def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """Return the BMI of each person from their weight and height."""
    try:
        checking_format(height)
        checking_format(weight)
        if len(height) != len(weight):
            raise ValueError("height and value dont habe the same size.")
        if any(x == 0 for x in height):
            raise ValueError("a height of 0 is impossible because"
                             " of division by 0.")
    except (TypeError, ValueError) as e:
        print(f"Error : {e}")
        return
    h = np.array(height)
    w = np.array(weight)
    return (w / h ** 2).tolist()


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Return for each bmi True if it's above the limits esle False."""
    try:
        checking_format(bmi)
    except (TypeError, ValueError) as e:
        print(f"Error : {e}")
    return [x > limit for x in bmi]


def main():
    height = [2.71, 1.15]
    weight = [165.3, 38.4]
    bmi = give_bmi(height, weight)
    print(bmi, type(bmi))
    print(apply_limit(bmi, 26))


if __name__ == "__main__":
    main()
