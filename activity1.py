with open("demo.txt", "w") as file:
    file.write("Dogs show many signs of their mood with their tails!")
file.close()

with open("demo.txt", "r") as file:
    data=file.readlines()
    print("words in file:")
    for line in data:
        word=line.split()
        print(word)
file.close()