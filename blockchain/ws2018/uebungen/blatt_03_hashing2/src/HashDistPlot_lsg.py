"""
Kurs: Blockchain Technologien
Übungsblatt 03
Aufgabe 3.3
Beschreibung: siehe Übungsblatt
Autor: Thorsten Knoll 
"""

import hashlib
import matplotlib.pyplot as plt
import numpy as np
import math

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
    for i in range(n):
        if algorithm == "SHA-256":
            intArray.append(hashSHA256((i).to_bytes(2, byteorder='big')))
        elif algorithm == "RIPEMD-160":
            intArray.append(hashRIPEMD160((i).to_bytes(2, byteorder='big')))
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
# ToDo: Try different values for n, bins and algorithm
intArray = np.asarray(buildIntArray(50000, "RIPEMD-160"))
plotHistogram(intArray, 1000)

