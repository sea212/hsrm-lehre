"""
Kurs: Blockchain Technologien
Übungsblatt 02
Aufgabe 2.9
Beschreibung: siehe Übungsblatt
Autor: Thorsten Knoll 
"""

class Prng:
    
    def __init__(self, seed, a, b, m):
        self.seed = seed
        self.a = a
        self.b = b
        self.m = m
        self.resultLast = self.seed
        
    def reseed (self, seed):
        self.seed = seed
        self.resultLast = self.seed
        
    def getNextNumber(self):
        # ToDo: Implementieren
        return 0
    
    def getArray(self, n):
        result = []
        # ToDO: Implementieren
        return result
    
    def getPeriodLength(self):
        # ToDo: Implementieren
        return 0       
            
def main():
    prng1 = Prng(5, 7, 12, 212)
    for i in range(10):
        print (prng1.getNextNumber())

    prng1.reseed(5)
    print (prng1.getArray(10))
    
    prng1.reseed(5)
    print (prng1.getPeriodLength())
    
if __name__== "__main__":
    main()
