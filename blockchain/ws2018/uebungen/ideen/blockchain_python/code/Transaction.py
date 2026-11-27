class Transaction:
    
    def __init__ (self, amount = '', sender = '', receiver = '', comment = ''):
        self.amount = amount
        self.sender = sender
        self.receiver = receiver
        self.comment = comment
    
    def setAmount(self, amount):
        self.amount = amount
    
    def setSender(self, sender):
        self.sender = sender
    
    def setReceiver(self, receiver):
        self.receiver = receiver
    
    def setComment(self, comment):
        self.comment = comment
        
    def setAll(self, amount, sender, receiver, comment):
        self.amount = amount
        self.sender = sender
        self.receiver = receiver
        self.comment = comment
   
    def printOut(self):
        print ('Amount:   ' + self.amount)
        print ('Sender:   ' + self.sender)
        print ('Receiver: ' + self.receiver)
        print ('Comment:  ' + self.comment)
        print ('')
