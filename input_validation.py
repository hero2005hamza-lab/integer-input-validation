def input_integer():

    text = input("Please enter an integer: ").strip()

    if text.isdecimal() or (len(text) > 1 and text[0] == "+" and text[1:].isdecimal()):
        return int(text)
    elif len(text) > 1 and text[0] == "-" and text[1:].isdecimal():
        return -int(text[1:])
    else:
        return None

def read_integer_until_valid():

    value = input_integer()

    while value is None :
        value = input_integer()

    return value