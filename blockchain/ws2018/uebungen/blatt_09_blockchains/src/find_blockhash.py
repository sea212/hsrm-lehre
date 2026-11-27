import hashlib
m = hashlib.sha256()
m.update(bytes.fromhex('0400000039fa821848781f027a2e6dfabbf6bda920d9ae61b63400030000000000000000ecae536a304042e3154be0e3e9a8220e5568c3433a9ab49ac4cbb74f8df8e8b0cc2acf569fb9061806652c27'))
m2 = m.digest()
m3 = hashlib.sha256()
m3.update(m2)
m4 = m3.hexdigest()
print("Hexdigest:")
print(m4)
m5 = "".join(map(str.__add__, m4[-2::-2] ,m4[-1::-2]))
print("Reverse Hexdigest:")
print(m5)
print("Copy & Paste this into a Blockexplorer and get the Blocknumber")

