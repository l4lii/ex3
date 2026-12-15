def bracket_validator(s: str) -> bool:
    data_dict: dict = {
        "(": ")",
        "[": "]",
        "{": "}",
    }
    pila_open: list = []
    for char in s:
        if char in data_dict.keys():
            pila_open.append(char)
        elif char in data_dict.values():
            if len(pila_open) <= 0:
                return False
            elif char != data_dict[pila_open[-1]]:
                return False
            else:
                pila_open.pop()
    return len(pila_open) == 0


if __name__ == "__main__":
    print(bracket_validator("()"))
    print(bracket_validator("()[]{}"))
    print(bracket_validator("(]"))
    print(bracket_validator("([)]"))
    print(bracket_validator("{[]}"))
    print(bracket_validator("hello(world)"))
    print(bracket_validator("((())"))
    print(bracket_validator(""))
