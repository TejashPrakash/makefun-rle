import os


def main():
    name = os.listdir("/input")[0]
    data = open("/input/" + name, "rb").read()
    out = bytearray()
    emit = out.__iadd__
    glyphs = (
        b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j",
        b"k", b"l", b"m", b"n", b"o", b"p", b"q", b"r", b"s", b"t",
        b"u", b"v", b"w", b"x", b"y", b"z",
    )
    pos = 0
    limit = len(data) - 1
    while pos < limit:
        glyph = glyphs[data[pos] - 97]
        pos += 1
        total = data[pos] - 48
        pos += 1
        while pos < limit and 48 <= data[pos] <= 57:
            total = total * 10 + data[pos] - 48
            pos += 1
        emit(glyph * total)
    emit(b"\n")
    target = "/output/" + os.path.splitext(name)[0] + ".out"
    with open(target, "wb") as handle:
        handle.write(out)


main()
