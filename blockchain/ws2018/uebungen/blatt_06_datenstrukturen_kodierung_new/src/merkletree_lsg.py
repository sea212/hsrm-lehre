class Merkletree:

  def __init__(self, leaf_list):
    self.leaf_list = leaf_list

  # Berechene Roothash durch Rekursion über Listen
  def calc_root(self, in_list):

    # Abbruchbedingung: Liste nur noch ein Element = roothash
    if len(in_list) == 1:
      return in_list[0]

    # Iterator für Liste (um immer zwei Elemente in der Schleife zu erhalten)
    iter_list = iter(in_list)
    # Liste mit den Hashs der neuen Knoten
    result = []

    # Fasse immer 2 Knoten zu einem neuen Knoten zusammen
    # Es entsteht eine neue liste mit Knoten (Länge nur noch halb so lang) 
    for element in iter_list:
      concat = ((element*1000)+next(iter_list))    
      new_node = self.hash_funktion(concat)
      result.append(new_node)
    
    print(result)

    # Rufe Rekursion auf
    return self.calc_root(result)


  # Calculate a list of hashs for the leafs in the tree
  def calc_leaf_hashs(self):
    result = []
    for element in self.leaf_list:
      result.append(self.hash_funktion(element))
    return result      
      
  # Calculate the hash of a value
  def hash_funktion(self, value):
    hash = ((value + 673) * 11) % 379
    return hash

# Main: Aufrufe des Funktionen
data_list = [501, 693, 215, 371, 159, 402, 913, 489, 501, 693, 215, 371, 159, 402, 913, 491]
print(data_list)
mt = Merkletree(data_list)
leaf_hashs = mt.calc_leaf_hashs()
print(leaf_hashs)
roothash = mt.calc_root(leaf_hashs)
print (roothash)

