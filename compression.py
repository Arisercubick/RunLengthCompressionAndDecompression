
def compression(msg):
    if (msg == ""):
        return ""
    compressed = ""
    count = 1
    for i in range(1, len(msg)):
        if (msg[i] == msg[i-1]):
            count += 1
        else:
            compressed += msg[i-1] + "[" + str(count) + "]"
            count = 1

    compressed += msg[-1] + "[" + str(count) + "]"
    return compressed


def main():
    print(compression("aaadddeeevvvvv"))
    print(compression("rrrtttttgggdde"))
    print(compression("ergda"))
    print(compression(""))
    print(compression(" ;';''"))
    print(compression("Hello there, how are you doing fine maan"))
    print(compression(input("Enter a string to compress: ")))


main()
