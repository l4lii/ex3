def string_sculptor(text: str) -> str:
    if text == "":
        return ""
    text = text.lower()
    l_text: list = list(text)
    length: int = len(l_text)
    i: int = 0
    up: bool = False
    while i < length:
        if l_text[i] in "abcdefghijklmnopqrstuvwxyz":
            if up is True:
                l_text[i] = l_text[i].upper()
            if up is False:
                up = True
            else:
                up = False
        elif l_text[i] == " ":
            up = False
        i += 1
    return "".join(l_text)


if __name__ == "__main__":
    print(string_sculptor("hello"))
    print(string_sculptor("Hello World"))
    print(string_sculptor("abc123def"))
    print(string_sculptor("Python3.9!"))
    print(string_sculptor(""))
