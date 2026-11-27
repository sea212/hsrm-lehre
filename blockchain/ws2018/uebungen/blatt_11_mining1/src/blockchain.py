from block import *
from transaction import *


class Blockchain:
    
#   NEU IN BLATT 09
    def __init__(self, name, difficulty):
        self.name = name
        self.difficulty = difficulty
        self.blockList = []
#   ENDE NEU
        
        # Build and append genesis Block (nr. 0)
        genesisBlock = Block()
        genesisBlock.setBlockNumber(0)
        genesisBlock.setLastBlockHash("0")
#       NEU IN BLATT 09
        genesisBlock.setNonce(0)
#       ENDE NEU
        tx1 = Transaction()
        tx1.setData(["0", "Init", "Init", "This is the"])
        tx2 = Transaction()
        tx2.setData(["0", "Init", "Init", "Genesis Block."])
        tx3 = Transaction()
        tx3.setData(["0", "Init", "Init", "There are no"])
        tx4 = Transaction()
        tx4.setData(["0", "Init", "Init", "real transactions"])
        tx5 = Transaction()
        tx5.setData(["0", "Init", "Init", "in this Block."])
        genesisBlock.appendTx(tx1)
        genesisBlock.appendTx(tx2)
        genesisBlock.appendTx(tx3)
        genesisBlock.appendTx(tx4)
        genesisBlock.appendTx(tx5)
        self.appendBlock(genesisBlock)

    def getNextBlockNumber(self):
        return len(self.blockList)
    
    def getActualBlockHash(self):
        return self.blockList[len(self.blockList) - 1].getBlockHash()

#   NEU IN BLATT 09
    def getDifficulty(self):
        return self.difficulty
#   ENDE NEU
        
    def appendBlock(self, block):
        # ToDo: Test the Block for correctness
        # ToDo: Tests: blockNumber, transactions, lastBlockHash
        self.blockList.append(block)
    
    def printOut(self):
        print("--------------------------------------")
        print("Blockchain: " + self.name)
#       NEU IN BLATT 09
        print("Difficulty: " + str(self.difficulty))
#       ENDE NEU
        print("--------------------------------------")
        for block in self.blockList:
            block.printOut()
