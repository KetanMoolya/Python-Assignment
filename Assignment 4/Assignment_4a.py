#Read a File and Handle Errors
try:
    with open("Sample1.txt","rt") as fd:
        print("Reading File Content:\n")

        for line in fd:
            print(line)


except FileNotFoundError:
    print("Error: The file sample.txt was not found.")
