"""
Kurs: Blockchain Technologien
Übungsblatt 03
Aufgabe 3.3
Beschreibung: siehe Übungsblatt
Autor: Thorsten Knoll 
"""

import hashlib
import matplotlib.pyplot as plt

# Calculates the hash-digest of a message with SHA-256
# @param message Takes a message as an array of bytes in big endian
# @return The SHA-256 digest as an integer
def hashSHA256(message):
    m = hashlib.sha256()
    m.update(message)
    return int.from_bytes(m.digest(), 'big')

# Calculates the hash-digest of a message with RIPEMD-160
# @param message Takes a message as an array of bytes in big endian
# @return The RIPEMD-160 digest as an integer
def hashRIPEMD160(message):
    m = hashlib.new('RIPEMD160')
    m.update(message)
    return int.from_bytes(m.digest(), 'big')

# Builds an integer array of hash-digests
# @param n Size of the integer array
# @param algorithm The hash-algorithm to use as a string ("SHA-256", "RIPEMD-160")
# @return An integer array of length n, filled with hash-digests
def buildIntArray(n, algorithm):
    intArray =[]
    # -------------------------------------------------
    # ToDo: Implement this function
    # -------------------------------------------------
    return intArray

# Plots a histogram of an integer array
# @param intArray Integer array to plot
# @param bins Number of bins for the histogram
def plotHistogram(intArray, bins):
    plt.hist(intArray, bins=bins)
    plt.ylabel('Anzahl Hashwerte')
    plt.xlabel('Wertebereich')
    plt.show()

# Builds an integer array and plots it as a histogram
# ----------------------------------------------------
# ToDo: Try different values for n, algorithm and bins
#       and save the histograms as pictures
# ----------------------------------------------------
"""
n = 10000
algorithm = "SHA-256"
bins = 1000
intArray = buildIntArray(n, algorithm)
plotHistogram(intArray, bins)
"""
# Als Integer
zahl = 100
print("Als Integer Zahl:")
print(zahl)

# Als bytearray
zahl_bytes = zahl.to_bytes(1, byteorder='big')
print("Als Bytearray:")
print(zahl_bytes)

# Als Hex-String
zahl_hex = zahl_bytes.hex()
print("Als Hex String:")
print(zahl_hex)

# Die Hashfunktionen nehmen bytearrays als input
print(hashSHA256(zahl_bytes))

