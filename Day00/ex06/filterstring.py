from sys import argv
from ft_filter import ft_filter


def filterstring(string: str, lenght: int):
    """Return the words of a string that are longer than a given length.

    The string is split on whitespace, then only the words whose length
    is strictly greater than `lenght` are kept.
    """
    return [n for n in ft_filter(lambda x: len(x) > lenght, string.split())]


def main():
    """Parse the command-line arguments and print the filtered words."""
    try:
        if len(argv) != 3:
            raise AssertionError("the arguments are bad")
        try:
            lenght = int(argv[2])
        except ValueError:
            raise AssertionError("argument is not an integer")
        res = filterstring(argv[1], lenght)
        print(res)
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
 