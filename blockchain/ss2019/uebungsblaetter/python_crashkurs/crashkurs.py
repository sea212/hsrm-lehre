#!/usr/bin/python
# -*- coding: utf-8 -*-

# These two lines usually start a python script.
# The second line allows utf-8 characters in the script
# (i.e., no complaint about äöüÄÖÜ etc.)

# a comment

"""
  a multiline
  comment
"""

# wörks (because of UTF-8 line above)

# simple types and operations
x = 2
y = 3.14
x = 'abcdef'   # dynamic typing (x is first an int, then a str)
x = "abcdef"
6+2
3**4
0 < 1
int(2.5)       # casting
not( True and False or "abc")
0 < 5 < 10     # multiple checks possible, = 0<5 and 5<10


# lists
lis = [1, 2.1, 'abc']
len(lis)
lis.append( [3,4] )  # adds one element (here, the list [3,4])
print (lis)
lis.extend( [3,4] )  # concatenates lists, i.e. adds two elements 3,4
print (lis)

# printing
print (lis, x, 'abc')  # print multiple things, comma-separated
print (lis[0])
a = 2; print (a)   # multiple commands in one line using semicolon
print ('%d %.5f %s' %(lis[0], lis[1], lis[2]))  # formatted printing


# slicing: a[start:end:steps]

a = [0,1,2,3,4,5,6,7,8,9]
print(a[:2])
print(a[2:5])
print(a[::-1])
print(a[::2])
print(a[7:2:-1])

# strings

a = "spam"
b = 'spam'
c = "spam's spam"
d = """hallo
       welt"""
a = a + a + a
a = 2*a
a[1]         # accessing chars/substrings by 'slicing'
a[:2]
a[:-1]
a[1:-1]

# string operations
a = "   some string\t with\t\t    mean\n separators\n\n   \n  "
print (a.find("string"))
print (a.upper())
print (a.split())
print (' or '.join(["apple", "banana", "cherry"])) 

# large number support
2**1000

# assignment by pattern matching
a,b = [1], [2,[3,5],4]

# nested list access
print (b[1][0])

# deleting from lists
print (b)
del b[1]
print (b)

# dictionaries
dic = {}
dic = {'spam': 2}
dic[1] = 3
print (dic)
print (dic.items())
print (dic.keys())
'spam' in dic      # check if key is in dictionary
'spam' in dic.values()

# try-except blocks
try:
  print (dic['nospam'])
except KeyError:
  print ('did not find key in dictionary')


# if-else statements
# (indentation!!!)
x = 2
if x==1:
  print ('eins')
elif x==2:
  print ('zwei')
else:
  print ('drei?')


# for-loops
lis = ['a', 'b', 'c']
for c in lis:
    print (c)
for i in range(3):
    print (lis[i])
for i,c in enumerate(lis):
    print (lis[i])
for key in dic:
    print (key, dic[key])
for key,value in dic.items():
    print (key,value)
for a,b in zip([1,3,5], [2,4,6]):
    print (a,b)


# while-loops
a = 1
while a<10:
  print (a); a += 1

# ternary operator, compare Java's " x<1 ? 2 : 3 "
print (2 if a<1 else 3)


# functions
def foo(a, b, c):
  return a+b+c


# list comprehension
print ([x**2 for x in range(1,11)])
print ([x**2 for x in range(1,11) if x%2==0])
print (['Schlüssel %s Wert %s' %(key,val) for key,val in dic.items()])


# classes
class MyFoo(object):

  def __init__(self, a):
      self.a = a

  def bar(self):
      print (self.a)

myfoo = MyFoo(10)
myfoo.bar()


# Conversions between int, hexstring and bytearray

a = 3**100                  # A very Long integer 
print(a)

b = hex(a)                  # int to hexstring including the prefix "0x"
print(b)
c = hex(a)[2:]              # int to hexstring without prefix            
print(c)            
d = int(c, 16)              # hexstring (base 16) to int
print(d)


b = a.to_bytes(32, byteorder='big')     # int to bytes (immutable)
print(b)
c = bytearray(b)                        # bytes to bytearray (not immutable)
print(c)
d = int.from_bytes(c, byteorder='big')  # bytes to int
print(d)


a = '5AF387'                            # A hexstring
print(a)
b = bytearray.fromhex(a)                # hexstring to bytearray
print(b)
c = b.hex()                             # bytearray to hexstring
print(c)
     


# modules
"""
import mymodule
mymodule.foo(10)
foo2 = mymodule.Foo(3)

import mymodule as mm
mm.foo(10)

from mymodule import foo
foo(10)

from mymodule import *
foo(10)
"""


# Main function
def main():
    print("Entered the main function")

# usually, python systems consist of multiple code files.
# In your 'main' file, this marks the main routine...
if __name__ == '__main__':
    main()



