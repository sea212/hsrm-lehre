#!/usr/bin/python3

import csv

from block import *
from blockchain import *
from transaction import *


class Blockchainclient:
    
    def __init__(self):
        self.mempool = []
        self.blockchain = Blockchain("MyBlockchain")
        
    def csvToMempool(self, filename):
        with open(filename) as csvfile:
            csvdata = csv.reader(csvfile)
            for row in csvdata:
                tx = Transaction()
                tx.setData(row)
                self.mempool.append(tx)
                                
    def buildBlockchain(self):
#        print("---------------------------------------------------")
#        print("TODO: Delete this print and implement the function!")
#        print("---------------------------------------------------")
        bl = Block()
        for index, mempoolTransaction in enumerate(list(self.mempool)):
            bl.appendTx(mempoolTransaction)
            self.mempool.pop(0)
            if (index % 5 == 4):
                bl.setBlockNumber(self.blockchain.getNextBlockNumber())
                bl.setLastBlockHash(self.blockchain.getActualBlockHash())
                self.blockchain.appendBlock(bl)
                bl = Block()
                
    def printMempool(self):
        print("--------------------------------------")
        print("Mempool: ")
        print("--------------------------------------")
        for transaction in self.mempool:
            transaction.printOut()

    def printBlockchain(self):
        self.blockchain.printOut()
            
def main():
    client = Blockchainclient()
    client.csvToMempool('buchhaltung.csv')
    client.printMempool()
    client.buildBlockchain()
    client.printBlockchain()
    client.printMempool()


if __name__== "__main__":
  main()
