def encryptFunct(file_name, key):
    fb = open(file_name)
    plain_text = fb.read().upper().strip().replace(" ", "")
    print("Plain Text: ", plain_text)
    encrypted = ""
    fb2 = open("encrypted.txt", "w")
        
    rows = int(key)
    cols = len(plain_text) // rows
    if ((len(plain_text) % rows) != 0):
        cols += 1
    rftable = [['X' for _ in range(cols)] for _ in range(rows)]
    inx = 0
    for c in range(cols):
        for r in range(rows):
            if (inx >= len(plain_text)):
                rftable[r][c] = 'X'
            else:
                rftable[r][c] = plain_text[inx]
            inx += 1
    for row in rftable:
        print("\t".join(str(value) for value in row))
    for r in range(rows):
        for c in range(cols):
            encrypted += rftable[r][c]

    fb2.write(encrypted)
    print("Encrypted: ", encrypted)


def decryptFunct(file_name, key):
    fb = open(file_name)
    encrypted = fb.read().upper().strip()
    print("Encrypted: ", encrypted)
    decrypted =""
    fb2 = open("decrypted.txt", "w")

    rows = int(key)
    cols = len(encrypted) // rows
    if ((len(encrypted) % rows) != 0):
        cols += 1
    rftable = [['X' for _ in range(cols)] for _ in range(rows)]
    inx = 0

    for r in range(rows):
        for c in range(cols):
            rftable[r][c] = encrypted[inx]
            inx += 1
    for row in rftable:
        print("\t".join(str(value) for value in row))
    for c in range(cols):
        for r in range(rows):
            decrypted += rftable[r][c]

    fb2.write(decrypted)
    print("Decrypted:", decrypted)

def main():
    while(True):
        print("1 for encryption, 2 for decryption, 3 to quit")
        option = int(input("Choose option:"))
        if (option == 1):
            key = input("Enter key:")
            file_name = input('Enter File Name: ')
            encryptFunct(file_name, key)

        elif (option == 2):
            key = input("Enter key:")
            file_name = input('Enter File Name: ')
            decryptFunct(file_name, key)
        elif (option == 3):
            break
        else:
            print("Invalid Option. Choose option again.")


if __name__ == "__main__":
    main()