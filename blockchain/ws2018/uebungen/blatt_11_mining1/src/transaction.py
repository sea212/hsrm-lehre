## Transaction holda a single transaction in 4 members.

class Transaction:
    
    ## Constructor function. Gets no parameters and initializes all members to None.
    def __init__ (self):
        self.amount = None
        self.sender = None
        self.receiver = None
        self.comment = None
            
    ## Setter function for the attributes. Takes a list cintaining 4 strings as input.
    def setData(self, data):
        self.amount = data[0]
        self.sender = data[1]
        self.receiver = data[2]
        self.comment = data[3]
        
    ## Getter function for the attributes. Returns a list with 4 strings as elements
    def getData(self):
        data = []
        data.append(self.amount)
        data.append(self.sender)
        data.append(self.receiver)
        data.append(self.comment)
        return data

    ## Prints the attributes in console
    def printOut(self):
        print(self.amount + " " + self.sender + " " + self.receiver + " " + self.comment)
