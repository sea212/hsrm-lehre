#!/usr/bin/env python3
# -*- coding: UTF-8 -*-

from hashlib import new as newhash
from hashlib import sha256
from math import ceil, log
from os import urandom

from base58 import b58encode
from fastecdsa import curve, ecdsa, keys

from blatt5 import KeyManager


# This class extens KeyManager by the functions to create
# Bitcoin raw adresses and adresses
class BitcoinAdressManager(KeyManager):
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

    # deduce a raw adress from a compressed or a uncompressed key
    def deduceRawAdress(self, name, compressed=True) -> int:
        # deduce public key (base16 string)
        if compressed:
            pubkey = self.deduce_pubkey(name, compression="compressed")
        else:
            pubkey = self.deduce_pubkey(name, compression="uncompressed")

        
        # create raw address
        # 1. SHA256(pubkey)
        pubkey = int(pubkey, 16)
        sha256_res = sha256(pubkey.to_bytes(ceil(log(pubkey)/log(256)), "big"))

        # 2. RIPEMD160(SHA256(pubkey))
        r160 = newhash("ripemd160")
        r160.update(sha256_res.digest()) # hex input (big endian)

        return r160.hexdigest()
        
    # Create valid bitcoin adress
    # TODO: Implement other Adress types
    def deduceAdress(self, name, atype="pkh", data=None, compressed=True) -> str:
        if not (atype in self.accounttypes):
            raise NameError("Unknown type ,,{0}''".format(atype))

        # get raw address
        raw_adress = self.deduceRawAdress(name)

        # append account type
        prefixed_raw_adress = self.accounttypes[atype] + raw_adress

        # double sha256 the prefixed_raw_adress
        firstsha = sha256(int(prefixed_raw_adress, 16).to_bytes(21, "big"))
        secondsha = sha256(firstsha.digest())
        
        # now we have accounttype || pkh || checksum
        pref_pkh_cs = prefixed_raw_adress + secondsha.hexdigest()[:8]
        ipkh_cs = int(pref_pkh_cs, 16)

        zeroes = 0

        # get prefixed zeroes:
        for c in self.accounttypes[atype]:
            if c != "0":
                break

            zeroes += 1

        zeroes = int(zeroes/2)

        # base58 encode it and we are done
        address = b58encode(ipkh_cs.to_bytes(ceil(log(ipkh_cs)/log(256)) + zeroes, "big"))
        return "".join( chr(c) for c in address )

def main():
    teststr = "Cryptography"
    km = BitcoinAdressManager()
    km.generate_privkey("key0")
    #km.add_privkey("key0", 0x484469699a5040e5eda197965781b680185dad18a3245375a84614d2aa1900a3)    
    # ---> Derived Adress: 1Bc5TEhgEJNFEUMyE81AtSYZzUpdKxjBRG
    privkey = km.get_privkey("key0")
    pubkey = km.deduce_pubkey("key0") # type: Curve.Point

    print("Private Key: {0}".format(hex(privkey)[2:]))
    print("Public Key:\n{0}".format(pubkey))
    print("Compressed Public Key: {0}".format(km.deduce_pubkey("key0", compression="compressed")))
    print("Derived PKH: " + km.deduceRawAdress("key0"))
    print("Derived Adress: "+ km.deduceAdress("key0", "tpkh"))
    print("Signing ,,{0}''\n".format(teststr))
    r, s = ecdsa.sign(teststr, privkey, curve=curve.secp256k1)
    print("r: {0}".format(hex(r)))
    print("s: {0}".format(hex(s)))
    valid = ecdsa.verify((r, s), teststr, pubkey, curve=curve.secp256k1)
    print("Verification: {0}\n".format("success" if valid else "failure"))



# execute main routine
if __name__ == "__main__":
    main()
