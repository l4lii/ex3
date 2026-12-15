def count_vowels(s: str) -> int:
    return sum(1 for char in s.lower() if char in "aeiouáéíóúü")


class Word():
    def __init__(self, word):
        self.word = word
        self.score = 0


def cryptic_sorter(strings: list[str]) -> list[str]:
    i = 0
    while i < len(strings):
        strings[i] = Word(strings[i])
        w = strings[i]

        # len
        w.score += len(w.word) * 1000

        # charcount
        cscore = 100
        for c in w.word:
            w.score += ord(c.lower()) * cscore
            cscore -= 10

        # vocali
        w.score += count_vowels(w.word) * 1

        # print(f"{w.word}: {w.score}")
        i += 1

    return sorted(strings, key=lambda w: w.score)


if __name__ == "__main__":
    ret = cryptic_sorter(["aaa", "bbb", "AAA", "BBB"])

    for r in ret:
        print(f"{r.word}: {r.score}")
    # print(cryptic_sorter(["aaa", "bbb", "AAA", "BBB"]))
    # print(cryptic_sorter(["hello", "world", "hi", "test"]))
    # print(cryptic_sorter([]))
    # print(cryptic_sorter([""]))

"""
Write a function that sorts a list of strings according to multiple criteria:
1. Primary sort: By string length (shortest first)
2. Secondary sort: ASCII order, except letters are compared case-insensitively
   (for strings of same length)
3. Tertiary sort: By number of vowels (ascending, for same length and lexically equal)
4. Equal strings will appear in the same order as in the input list.
"""
