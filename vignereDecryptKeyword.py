cipher = "XKJUROWMLLPXWZNPIMBVBQJCNOWXPCCHHVVFVSLLFVXHAZITYXOHULXQOJAXELXZXMYJAQFSTSRULHHUCDSKBXKNJQIDALLPQSLLUHIAQFPBPCIDSVCIHWHWEWTHBTXRLJNRSNCIHUVFFUXVOUKJLJSWMAQFVJWJSDYLJOGJXDBOXAJULTUCPZMPLIWMLUBZXVOODYBAFDSKXGQFADSHXNXEHSARUOJAQFPFKNDHSAAFVULLUWTAQFRUPWJRSZXGPFUTJQIYNRXNYNTWMHCUKJFBIRZSMEHHSJSHYONDDZZNTZMPLILRWNMWMLVURYONTHUHABWNVW"

def findKeyword(cipher):
    similarities = []
    size = len(cipher)
    startinginx = 1
    while startinginx < (size/2):
        inx = 0
        similarsum = 0
        while inx <= ((size - 1) - startinginx):
            #cipher[startinginx + inx] = top row of decryption process
            #cipher[inx] = all the bottom rows of the decryption 

            #print(cipher[startinginx + inx], " ", cipher[inx])
            if (cipher[startinginx + inx] == cipher[inx]):
                similarsum += 1
            inx += 1
        #print("End of Round: ", similarsum)
        similarities.append(similarsum)
        startinginx += 1

    print(similarities)




if __name__ == "__main__":
    findKeyword(cipher)