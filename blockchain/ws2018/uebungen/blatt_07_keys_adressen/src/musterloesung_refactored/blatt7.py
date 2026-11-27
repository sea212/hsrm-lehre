#!/usr/bin/env python3
# -*- coding: UTF-8 -*-


"""
Kurs: Blockchain Technologien
Übungsblatt 07
Beschreibung: siehe Übungsblatt
Autor: Harald Heckmann 
Edit: Thorsten Knoll
"""

from hashlib import new as newhash
from hashlib import sha256
from os import system
import json

from base58 import b58encode
from fastecdsa import curve, ecdsa, keys

from blatt5 import KeyManager


# This class extens KeyManager by the functions to create
# Bitcoin raw addresses and addresses
class BitcoinAddressManager(KeyManager):

    def __init__(self, curve0=curve.secp256k1, bit_length=256):
        super().__init__(curve0=curve.secp256k1, bit_length=256)

        # init dictionary
        self.accounttypes = dict()

        # pubkeyhash
        self.accounttypes["pkh"] = "00"
        # testnet pubkeyhash
        self.accounttypes["tpkh"] = "6F"
        # script hash
        self.accounttypes["sh"] = "05"
        # testnet scripthash
        self.accounttypes["tsh"] = "C4"


    # Derive a raw address from a compressed or a uncompressed key
    def derive_raw_address(self, name, compressed=True) -> int:

        # Derive public key (base16 string) as compressed or uncompressed
        if compressed:
            pubkey = self.derive_pubkey(name, compression="compressed")
        else:
            pubkey = self.derive_pubkey(name, compression="uncompressed")

        # Create raw address in two steps:
        # 1. step: SHA256(pubkey)
        pubkey_bytes = bytes.fromhex(pubkey)
        sha256_res = sha256(pubkey_bytes)

        # 2. step: RIPEMD160(SHA256(pubkey))
        r160 = newhash("ripemd160")
        r160.update(sha256_res.digest()) # hex input (big endian)

        # r160.hexdigest() always returns a HEX-string 
        # of length 160 bit (20 bytes), incl. leading zeroes. 
        return r160.hexdigest()
        

    # Derive a valid bitcoin address
    # Supported: Mainnet pkh, sh and Testnet tpkh, tsh
    def derive_address(self, name, atype="pkh", compressed=True) -> str:

        # Check for valid addresstype
        if not (atype in self.accounttypes):
            raise NameError("Unknown type ,,{0}''".format(atype))

        # Get raw address (20 bytes as HEX-string)
        raw_address = self.derive_raw_address(name, compressed)

        # Prefix account type (then 21 bytes as HEX-string)
        prefixed_raw_address = self.accounttypes[atype] + raw_address

        # Double SHA-256 the prefixed_raw_address
        prefixed_raw_address_bytes = bytes.fromhex(prefixed_raw_address)
        first_sha = sha256(prefixed_raw_address_bytes)
        second_sha = sha256(first_sha.digest())
        
        # Concat: (accounttype || pkh || checksum) as HEX-string (then 25 bytes)
        pref_pkh_cs = prefixed_raw_address + second_sha.hexdigest()[:8]        
        pref_pkh_cs_bytes = bytes.fromhex(pref_pkh_cs)

        # base58 encode, convert to string and we have an address
        address = b58encode(pref_pkh_cs_bytes).decode('utf-8')

        return address

def main():

    bam         = BitcoinAddressManager()

    # Menu for starting options (load or generate key)
    while (True):
      system('clear')
      print("Bitcoin Address Manager")
      print("-----------------------------------------------")
      print("What to do ? ")
      print("1. Load keystore from file ,,keystore_testvector''")
      print("2. Generate new private key")
      answer = input("Enter number: ")
      if (answer == "1"):
        bam.read_keystore("keystore_testvector")
        system('clear')
        break
      if (answer == "2"):
        bam.generate_privkey("key0")
        system('clear')
        break     
    
    # Try the testvectors from "Übungsblatt 07" with the following line (instead of the menu above):
    # bam.add_privkey("key0", 0xcf0e61b0eba0cb5f1e87c191e5498a7e4388f49baf6c8bf5774ebd49f093f7f7)

    privkey     = bam.get_privkey("key0")
    pubkey      = bam.derive_pubkey("key0", compression = "compressed")
    raw_address = bam.derive_raw_address("key0", compressed = True)
    address     = bam.derive_address("key0", "tpkh", compressed = True)

    print("Bitcoin Address Manager")
    print("-----------------------------------------------")
    print("Private Key:           " + (hex(privkey)[2:]))
    print("Public Key:            " + pubkey)
    print("Derived raw address:   " + raw_address)
    print("Derived address:       " + address)

    # Write keystore to file
    # bam.write_keystore("keystore_testvector")

    # Write all data to a file "bitcoin_address"
    bitcoin_address = {"private key" : privkey, "public key" : pubkey, "raw address" : raw_address, "address" : address}
    with open("bitcoin_address", 'w') as address_file:
      address_file.write(json.dumps(bitcoin_address))

# execute main routine
if __name__ == "__main__":
    main()

