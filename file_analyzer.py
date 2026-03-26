filename = input("Enter file name: ")

try:
    with open(filename, "r") as file:
        lines = file.readlines()

    line_count = len(lines)
    word_count = 0
    char_count = 0

    for line in lines:
        words = line.split()
        word_count += len(words)
        char_count += len(line)

    print("\nFile Analysis:")
    print("Lines:", line_count)
    print("Words:", word_count)
    print("Characters:", char_count)

except FileNotFoundError:
    print("File not found.")
