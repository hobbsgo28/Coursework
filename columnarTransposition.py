plaintextlist = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
#use int(ord(ch)) for ascii values

def createEncryptTable(text, rows, cols):
    transpositionTable = [['-' for _ in range(cols)] for _ in range(rows)]

    inx = 0
    for r in range(rows):
        for c in range(cols):
            if (inx >= len(text)):
                transpositionTable[r][c] = '-'

            else:
                transpositionTable[r][c] = text[inx]

            inx += 1
    return transpositionTable

def getEncryptedText(inxList, cols, rows, transpositionTable):
    encryptedText = ''
    for c in range(cols):
        smallest = min(inxList)
        firstCol = inxList.index(smallest)
        for r in range(rows):
            encryptedText += transpositionTable[r][firstCol]

        inxList[firstCol] = 50 #if use ascii change to 100
    return encryptedText

def encryptFunct(file_name, key):
    fb = open(file_name)
    plain_text = fb.read().upper().replace(' ', '-')
    print("Plain Text: ", plain_text)

    basicKey = '' #key without the repeating charcters 
    for ch in key:
        if ch not in basicKey:
            basicKey += ch
    newKey = basicKey.upper()
    cols = len(newKey)
    rows = (len(plain_text) // cols)

    if ((len(plain_text) % cols) != 0):
        rows += 1
    
    #lists the alphabetical index of the key 
    inxList =[]
    for ch in newKey:
        inxList.append(plaintextlist.index(ch))
    
    transpositionTable = createEncryptTable(plain_text, rows, cols)

    encrypted =''
    encrypted = getEncryptedText(inxList, cols, rows, transpositionTable)

    print("Encrypted Round 1: ", encrypted)

    transpositionTable2 = createEncryptTable(encrypted, rows, cols)
        
    #lists the alphabetical index of the key 
    inxList =[]
    for ch in newKey:
        inxList.append(plaintextlist.index(ch))

    encrypted2 =''
    encrypted2 = getEncryptedText(inxList, cols, rows, transpositionTable2)

    fb2 = open("encrypted.txt", "w")

    fb2.write(encrypted2)
    print("Encrypted Round 2: ", encrypted2)

def createDecryptTable(text, key, rows, cols):
    transpositionTable = [['X' for _ in range(cols)] for _ in range(rows)]

    #lists the alphabetical index of the key 
    inxList = []
    for ch in key:
        inxList.append(plaintextlist.index(ch))
    #adds the encrypted text to the table based on the row 0 alphapetical index
    inx = 0
    for c in range(cols):
        smallest = min(inxList)
        firstCol = inxList.index(smallest)
        for r in range(rows):
            if (inx >= len(text)): #should not need this with decryption table if done right 
                transpositionTable[r][firstCol] = '-'
            else:
                transpositionTable[r][firstCol] = text[inx]
            inx += 1
        inxList[firstCol] = 50
    return transpositionTable

def decryptFunct(file_name, key):
    fb = open(file_name)
    encrypted = fb.read().upper().strip()
    print("Encrypted: ", encrypted)

    basicKey = '' #key without repeating charcters 
    for ch in key:
        if ch not in basicKey:
            basicKey += ch
    
    newKey = basicKey.upper()
    cols = len(newKey)
    rows = (len(encrypted) // cols)
    if ((len(encrypted) % cols) != 0):
        rows += 1

    transpositionTable = createDecryptTable(encrypted, newKey, rows, cols)

    decrypted =''
    for r in range(rows):
        for c in range(cols):
            decrypted += transpositionTable[r][c]

    print("Decrypted Round 1:", decrypted)

    transpositionTable2 = createDecryptTable(decrypted, newKey, rows, cols)

    decrypted2 =''
    for r in range(rows):
        for c in range(cols):
            decrypted2 += transpositionTable2[r][c]

    fb2 = open("decrypted.txt", "w")

    fb2.write(decrypted2)
    print("Decrypted Round 2:", decrypted2)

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
