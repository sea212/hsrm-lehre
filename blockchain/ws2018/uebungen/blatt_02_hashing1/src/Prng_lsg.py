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
        result = 0
        result = ((self.a * self.resultLast) + self.b) % self.m
        self.resultLast = result
        return result
    
    def getArray(self, n):
        result = []
        for i in range (n):
            result.append(self.getNextNumber())
        return result
    
    def getPeriodLength(self):
        temp = self.getArray(self.m)
        x0 = temp[0]
        count = 0
        for el in temp[1:]:
            count += 1
            if el == x0:
                return count
        
            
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
