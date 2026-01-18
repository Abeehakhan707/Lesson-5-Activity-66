with open("codingal.txt", "w") as file:
    file.write("i am a student and i am doing fileing in python")
file.close()

with open("codingal.txt", "r") as file:
    print(file.read())
file.close()  

with open("codingal.txt", "r") as file:
    data = file.read()
    print ("words in file are")
    for line in data:
        word = line.split()
        print(word)
    print(file.read())
file.close()    