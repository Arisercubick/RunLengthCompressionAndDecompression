
def decompression(msg):
    if msg == "":
        return ""
    decompression = ""
    count = 0
    character = ''
    min = 0
    max = 0

    for i in range(0, len(msg)):
        if msg[i] == "[":
            character = msg[i-1]
            min = i
        elif msg[i] == "]":
            max = i
            number = ""
            for j in range(min+1, max):
                number += msg[j]
            number = int(number)

            decompression += character * number

    return decompression


def test():
    print(decompression("e[1]r[1]g[1]d[1]a[1]"))
    print(decompression("r[3]t[5]g[3]d[2]e[1]"))
    print(decompression("a[3]d[3]e[3]v[5]"))
    print(decompression(
        "H[1]e[1]l[2]o[1] [1]t[1]h[1]e[1]r[1]e[1],[1] [1]h[1]o[1]w[1] [1]a[1]r[1]e[1] [1]y[1]o[1]u[1] [1]d[1]o[1]i[1]n[1]g[1] [1]f[1]i[1]n[1]e[1] [1]m[1]a[2]n[1]"))


test()
