import hashlib


class Block:
    
    def __init__(self):
        self.blockNumber = None
        self.lastBlockHash = None
        self.transactionList = []
        
    def setBlockNumber(self, blockNumber):
        self.blockNumber = blockNumber
        
    def setLastBlockHash(self, lastBlockHash):
        self.lastBlockHash = lastBlockHash

    def getBlockNumber(self):
        return self.blockNumber

    def getLastBlockHash(self):
        return self.lastBlockHash      
   
    def getBlockHash(self):
        # ToDo: check for all attributes beeing not empty and list == 5 elements
        blockHash = hashlib.sha256()
        blockHash.update(str(self.blockNumber).encode('utf-8'))
        blockHash.update(self.lastBlockHash.encode('utf-8'))
        for transaction in self.transactionList:
            for field in transaction.getData():
                blockHash.update(field.encode('utf-8'))
        return blockHash.hexdigest()

    def appendTx(self, transaction):
        if (len(self.transactionList) >= 5):
            print ('Could not append Tx. List is full.')
        else:
            self.transactionList.append(transaction)

    def printOut(self):
        print("Block Number:  " + str(self.blockNumber))
        print("LastBlockHash: " + self.lastBlockHash)
        print("BlockHash:     " + self.getBlockHash())
        print("Transactions:  ")
        for transaction in self.transactionList:
            transaction.printOut()
        print("--------------------------------------")
