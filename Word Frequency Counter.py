Program = True
print("Type \"Exit The Program\" and press Enter to stop the program")
while Program == True:
    text = input("Write a sentence or a piece of text below: \n")
    if text == "Exit The Program":
        print("Exiting")
        Program = False
    if Program == False:
        continue
    words = text.split()
    Words = {}
    n = 0
    last_word = 0
    for word in words:
        n = 0
        for reference in Words:
            if word == reference:
                n += 1
        n += 1
        if n > 1:
            value = Words[word]
            value += 1
            Words[word] = value
        else:
            Words[word] = 1
        last_word = word
    print(Words)
    
