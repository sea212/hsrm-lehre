class Block:
    
    def __init__(self):
        self.blocknumber = None
        self.hashLastBlock = None
        self.transactionList = []
        
    def setBlocknumber(self, blocknumber):
        self.blocknumber = blocknumber
        
    def setHashLastBlock(self, hashLastBlock):
        self.hashLastBlock = hashLastBlock
    
    def appendTx(self, transaction):
        if (len(self.transactionList) >= 5):
            print ('Could not append Tx. List is full.')
        else:
            self.transactionList.append(transaction)
        
    def printOut(self):
        print ('----------------------------------------------')
        print ('Block Number:     ' + str(self.blocknumber))
        print ('Hash Last Block:  ' + self.hashLastBlock)
        print('')
        print ('Transaction List: ')
        for tx in self.transactionList:
            tx.printOut()
        print ('----------------------------------------------')
