import os

LETTERS = (
    b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j", b"k", b"l", b"m",
    b"n", b"o", b"p", b"q", b"r", b"s", b"t", b"u", b"v", b"w", b"x", b"y", b"z",
)


def main():
    name = os.listdir("/input")[0]
    data = open("/input/" + name, "rb").read()
    out = bytearray()
    letters = LETTERS
    i = 0
    n = len(data) - 1
    while i < n:
        letter = letters[data[i] - 97]
        i += 1
        count = 0
        while i < n and 48 <= data[i] <= 57:
            count = count * 10 + data[i] - 48
            i += 1
        out += letter * count
    out += b"\n"
    open("/output/" + os.path.splitext(name)[0] + ".out", "wb").write(out)


main()
