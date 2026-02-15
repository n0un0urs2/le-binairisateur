from math import *

allCharacters = ["0", "1", "2","3","4","5","6","7","8","9",
                 "a","b", "c", "d", "e", "f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z",
                 "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z",
                 " ", ".", "!", "?", ",", "/",
                 "é", "è", "à", "&", "-", "ç", "=", "^", "ù", "*", "$", "€", "%"]

## le mot 0 et 1 doivent autant de caractères
wordFor0 = "nez "
wordFor1 = "gros"

numOfCharacters = len(allCharacters)
maxNumberOfBits = 0
while 2**maxNumberOfBits < numOfCharacters:
    maxNumberOfBits = maxNumberOfBits + 1

def honkbonker(bitChain):
    newhonkbonkchain = ""
    for number in bitChain:
        if number == "1":
            newhonkbonkchain = newhonkbonkchain + wordFor1
        else:
            newhonkbonkchain = newhonkbonkchain + wordFor0

    ##print("new chain:", newhonkbonkchain)
    return newhonkbonkchain

def numberToBinary(number):
    bitChain = ""
    for i in range(maxNumberOfBits):
        if number - 2**(maxNumberOfBits - (i + 1)) >= 0:
            number -= 2**(maxNumberOfBits - (i + 1))
            bitChain = "1" + bitChain
        else:
            bitChain = "0" + bitChain

    ##print(bitChain)
    return honkbonker(bitChain)

def letterToNumber(letter):
    ##print("index: ", allCharacters.index(letter))
    return numberToBinary(allCharacters.index(letter))

def encode(msg):
    encodedMsg = ""
    for letter in msg:
        encodedMsg = encodedMsg + letterToNumber(letter)
    
    ##print(encodedMsg)
    return encodedMsg

##encode("bonne annee 2026!")

def numToLetter(number):
    return allCharacters[number]

def bitsToNumber(bitsChain):
    numTotal = 0
    ##print(bitsChain)
    for bitIndex in range(len(bitsChain)):
        if bitsChain[bitIndex] == "1":
            numTotal += 2**bitIndex
    return numToLetter(numTotal)

def honkbonktobits(honkbonkchain):
    ##print("singular chain: ", honkbonkchain)
    bitsChain = ""
    for i in range(len(honkbonkchain)//4):
        if honkbonkchain[i*4:i*4+4] == wordFor0:
            bitsChain = bitsChain + "0"
        else:
            bitsChain = bitsChain + "1"

    return bitsToNumber(bitsChain)

def decode(msg):
    decodedMsg = ""
    ##print(msg)
    for numberOfChainToDecrypt in range(len(msg)//(4*maxNumberOfBits)):
        decodedMsg = decodedMsg + honkbonktobits(msg[numberOfChainToDecrypt*(4*maxNumberOfBits): numberOfChainToDecrypt*(4*maxNumberOfBits) + (4*maxNumberOfBits)])
    
    return decodedMsg

##print("")
##magicMessage = "honkbonk"
##encodedMagicMessage = encode(magicMessage)
##print("Message codé: ", encodedMagicMessage)
##decodedMagicMessage = decode(encodedMagicMessage)
##print("Message décodé: ",decodedMagicMessage)

print("")
print("Pour coder un message, écris: encode(*message à coder*)")
print("Pour décoder un message, écris: decode(*message à décoder*)")
print("Mets tes textes entre guillemets pour valeur string")

print(encode("coucou"))