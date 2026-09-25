#monoalphabetic cipher with key= word 
plaintextlist = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
substitutionTable = []

def encryptFunct(file_name, key):
    #creates the substituion table
    for ch in key:
        if ch not in substitutionTable:
            substitutionTable.append(ch)
    for i in plaintextlist:
        if i not in substitutionTable:
            substitutionTable.append(i)
    #encrypts plaintext and stores in file
    fb = open(file_name)
    plain_text = fb.read().upper().strip()
    print("Plain Text: ", plain_text)
    encrypted = ""
    fb2 = open("encrypted.txt", "w")
    for ch in plain_text:
        inx = plaintextlist.index(ch)
        cip_chr_val = substitutionTable[inx]
        encrypted = encrypted + cip_chr_val

    fb2.write(encrypted)
    print("Encrypted: ", encrypted)


def decryptFunct(file_name, key):
    #creates the substitution table
    for ch in key:
        if ch not in substitutionTable:
            substitutionTable.append(ch)
    for i in plaintextlist:
        if i not in substitutionTable:
            substitutionTable.append(i)
    #decrypts cipher and stores in file
    fb = open(file_name)
    encrypted = fb.read().upper().strip()
    print("Encrypted: ", encrypted)
    decrypted =""
    fb2 = open("decrypted.txt", "w")
    for ch in encrypted:
        inx = substitutionTable.index(ch)
        plaintext_val = plaintextlist[inx]
        decrypted += plaintext_val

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