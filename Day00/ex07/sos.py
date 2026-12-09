from sys import argv


def morse_cump(text: str) -> str:
    morse = {
        "A" : ".-", "B" : "-...", "C" : "-.-.", "D" : "..", 
        "E" : ".", "F" : "..-.", "G" : "--.", "H" : "....", 
        "I" : "..", "J" : ".---", "K" : "-.-", "L" : ".-..", 
        "M" : "--", "N" : "-.", "O" : "---", "P" : ".--.", 
        "Q" : "--.-", "R" : ".-.", "S" : "...", "T" : "-", 
        "U" : "..-", "V" : "...-", "W" : ".--", "X" : "-..-", 
        "Y" : "-.--", "Z" : "--..",
        "1" : ".----", "2" : "..---", "3" : "...--", "4" : "....-", 
        "5" : ".....", "6" : "-....", "7" : "--...", "8" : "---..", 
        "9" : "----.", "0" : "-----", " " : "/"
    }
    res = []
    for char in text:
        if not (char.isalnum() or char == " "):
            raise AssertionError("the arguments are bad")
        res.append(morse[char.upper()])
    return " ".join(res)

    # Another way to write it -> to learn and implement
    # if not all(char.isalnum() or char == " " for c in text)
        # raise AssertionError("the arguments are bad")


def main():
    try:
        if len(argv) != 2:
            raise AssertionError("bad input")
        print(morse_cump(argv[1]))
    except AssertionError as e:
        print(f"AssertionError: {e}")

if __name__ == "__main__":
    main()