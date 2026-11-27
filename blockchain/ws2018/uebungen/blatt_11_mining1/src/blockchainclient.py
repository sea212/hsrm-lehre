#!/usr/bin/python3

import csv
import datetime
import sys as sys

import matplotlib.pyplot as plt
from block import *
from blockchain import *
from transaction import *


class Blockchainclient:
    
#   NEU IN BLATT 09
    def __init__(self, difficulty):
        self.mempool = []
        self.blockchain = Blockchain("MyBlockchain", difficulty)
#   ENDE NEU

    def csvToMempool(self, filename):
        with open(filename) as csvfile:
            csvdata = csv.reader(csvfile)
            for row in csvdata:
                tx = Transaction()
                tx.setData(row)
                self.mempool.append(tx)
                                
    def buildBlockchain(self):
        bl = Block()
        for index, mempoolTransaction in enumerate(list(self.mempool)):
            bl.appendTx(mempoolTransaction)
            self.mempool.pop(0)
            if (index % 5 == 4):
                bl.setBlockNumber(self.blockchain.getNextBlockNumber())
                bl.setLastBlockHash(self.blockchain.getActualBlockHash())
#               NEU IN BLATT 09
                nonce = self.mineBlock(bl)
                if (nonce == -1):
                    print("No Hash for Block " + str(bl.getBlockNumber()) + " found!")
                    exit()
                bl.setNonce(nonce)
#               ENDE NEU
                self.blockchain.appendBlock(bl)
                bl = Block()

    def mineBlock(self, block):
        print("---------------------------------------------------")
        print("TODO: Delete this print and implement the function!")
        print("---------------------------------------------------")
###        print("Mining Block Number: " + str(block.getBlockNumber()))
#        resultNonce = -1
#        while (resultNonce < sys.maxsize):
#            resultNonce += 1
#            difficulty = self.blockchain.getDifficulty()
#            binaryString = ""
#            for i in range(difficulty):
#                binaryString += "0"
#            block.setNonce(resultNonce)
#            resultHash = block.getBlockHash()
#            resultHashBinary = bin(int(resultHash, 16))[2:].zfill(256)
#            if (resultHashBinary[0:difficulty] == binaryString):
#                return resultNonce
        return -1

    def printMempool(self):
        print("--------------------------------------")
        print("Mempool: ")
        print("--------------------------------------")
        for transaction in self.mempool:
            transaction.printOut()

    def printBlockchain(self):
        self.blockchain.printOut()
            
def main():
#   NEU IN BLATT 09
    diffStart = 5
    diffEnd = 18
    runtimes = []
    for difficulty in range (diffStart, diffEnd):
        print("----------------------------")
        print("Difficulty: " + str(difficulty))
        client = Blockchainclient(difficulty)
        client.csvToMempool('buchhaltung.csv')
        startTime = datetime.datetime.utcnow()
        client.buildBlockchain()
        endTime = datetime.datetime.utcnow()
        blockRuntime = (endTime-startTime)/4
        runtimes.append(blockRuntime.total_seconds())
        print("Avg. Block Runtime : " + str(blockRuntime))
        print("----------------------------")

    for time in runtimes:
        print(time)

    xaxis = range(diffStart, diffEnd)
    plt.plot(xaxis,runtimes)
    plt.xlabel('Difficulty in leading zero-bits')
    plt.ylabel('Avg. Mining time per block')
    plt.show()
#   ENDE NEU

if __name__== "__main__":
  main()
