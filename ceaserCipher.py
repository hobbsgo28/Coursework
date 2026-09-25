def encryptFunct(file_name, key):
    fb = open(file_name)
    plain_text = fb.read().upper().strip()
    print("Plain Text: ", plain_text)
    encrypted = ""
    fb2 = open("encrypted.txt", "w")
    for ch in plain_text:
        cip_chr_val = int(ord(ch) + key)
        #checks that cipher values do not exceed char ascii range 
        while (cip_chr_val > 90):
            cip_chr_val = 64 + (cip_chr_val - 90)
        while (cip_chr_val < 65):
            cip_chr_val = 91 - (65 - cip_chr_val)
        encrypted += (chr(cip_chr_val))

    fb2.write(encrypted)
    print("Encrypted: ", encrypted)


def decryptFunct(file_name, key):
    fb = open(file_name)
    encrypted = fb.read().upper().strip()
    print("Encrypted: ", encrypted)
    decrypted =""
    fb2 = open("decrypted.txt", "w")
    for ch in encrypted:
        cip_chr_val = int(ord(ch) - key)
        #checks that cipher values do not exceed char ascii range 
        while (cip_chr_val < 65):
            cip_chr_val = 91 - (65 - cip_chr_val)
        while (cip_chr_val > 90):
            cip_chr_val = 64 + (cip_chr_val - 90)
        decrypted += chr(cip_chr_val)

    fb2.write(decrypted)
    print("Decrypted:", decrypted)

def main():
    while(True):
        print("1 for encryption, 2 for decryption, 3 to quit")
        option = int(input("Choose option:"))
        if (option == 1):
            key = int(input("Enter key:"))
            file_name = input('Enter File Name: ')
            encryptFunct(file_name, key)
        elif (option == 2):
            key = int(input("Enter key:"))
            file_name = input('Enter File Name: ')
            decryptFunct(file_name, key)
        elif (option == 3):
            break
        else:
            print("Invalid Option. Choose option again.")


if __name__ == "__main__":
    main()
