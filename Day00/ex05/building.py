from sys import argv
from sys import stdin


def count_all_type(text: str):
    """'count_all_type' Count and print the character types.

    Types: upper, lower, punctuation, spaces and digits.
    """
    upper = lower = punct = space = digits = 0
    punctuation = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    for char in text:
        if char.isupper():
            upper += 1
        elif char.islower():
            lower += 1
        elif char in punctuation:
            punct += 1
        elif char.isdigit():
            digits += 1
        elif char.isspace():
            space += 1
    print(f"The text contains {len(text)} characters:")
    print(f"{upper} upper letters")
    print(f"{lower} lower letters")
    print(f"{punct} punctuation marks")
    print(f"{space} spaces")
    print(f"{digits} digits")


def main():
    """'main'
    Get the text from argv or stdin, then count its characters.
    """
    try:
        if len(argv) > 2:
            raise AssertionError("more than one argument is provided")
        if len(argv) == 2 and argv[1] != "":
            text = argv[1]
        else:
            print("What is the text to count")
            text = stdin.readline()
        count_all_type(text)
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
