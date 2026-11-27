#!/usr/bin/env python3
# -*- coding: UTF-8 -*-

from os import urandom

from fastecdsa import curve, ecdsa, keys, util, point


class KeyManager(object):
    # Init Keystore and select curve
    def __init__(self, curve0=curve.secp256k1, bit_length=256):
        self.__keystore = dict() # name -> priv_key
        self._curve = curve0
        self._length = bit_length

    def __str__(self):
        return str(self.__keystore)
    
    # generate a private key, store it in the keystore
    def generate_privkey(self, name) -> int:
        if (name in self.__keystore):
            raise NameError("Private key already tagged with ,,{0}''".format(name))

        # Generate private key
        priv_key_bytes = urandom(32)

        # Save private key as number. We don't really care about the byteorder
        self.__keystore[name] = int.from_bytes(priv_key_bytes, byteorder="big")

    def add_privkey(self, name, key):
        if (name in self.__keystore):
            raise NameError("Private key already tagged with ,,{0}''".format(name))

        # check if private key has the correct bit length
        if (key.bit_length() > self._length):
            raise TypeError("Private key too short ({0} bits required)".format(
                                self._length))

        self.__keystore[name] = key

    # get private key
    def get_privkey(self, name) -> int:
        if not (name in self.__keystore):
            raise NameError("No private key tagged with ,,{0}''".format(name))

        return self.__keystore[name]

    # deducing public key: (x,y) format
    # compression options: none (type Curve.Point), compressed, uncompressed
    def deduce_pubkey(self, name, compression="none") -> (int, int):
        if not (name in self.__keystore):
            raise NameError("No private key tagged with ,,{0}''".format(name))

        pubkey = keys.get_public_key(self.__keystore[name], self._curve)
        # get public key as Curve.Point
        if (compression == "none"):
            return pubkey

        # get uncompressed public key as string
        if (compression == "uncompressed"):
            return "04" + hex(pubkey.x).replace("0x", "") + hex(pubkey.y).replace("0x", "")

        # get compressed public key as string
        prefix = "02"

        if (pubkey.y & 1):
            prefix = "03"

        comp_pubkey = prefix + hex(pubkey.x).replace("0x", "")

        return comp_pubkey

def main():

    # AUFGABE 5.1:

    print ("AUFGABE 5.1:")

    teststr = "Happy10thBirthdayBitcoiny"

    km = KeyManager()
    km.generate_privkey("key0")
    privkey = km.get_privkey("key0")
    pubkey = km.deduce_pubkey("key0") # type: Curve.Point

    print("Private Key: {0}".format(hex(privkey)[2:]).upper())
    print("Public Key:\n{0}".format(pubkey).upper())
    print("Compressed Public Key: {0}".format(km.deduce_pubkey("key0", "compressed")).upper())
    print("Signing ,,{0}''\n".format(teststr))
    r, s = ecdsa.sign(teststr, privkey, curve=curve.secp256k1)
    print("r: {0}".format(hex(r)).upper())
    print("s: {0}".format(hex(s)).upper())
    

    # AUFGABE 5.2:

    print("AUFGABE 5.2")

    teststr = "Cryptography"

    pub_key_x = int("CC8184615FF303D5D632D1393B3F95577FC58551583233B852497B56FFD7F914", 16)
    pub_key_y = int("1663A486591795A18F6C84335798434F1F55B47026BD28C64C44762C3BF5A259", 16)

    pubkey = point.Point(pub_key_x, pub_key_y, curve=curve.secp256k1)
    r = int("DCDB1D79D733CBF8A995C6A397FB9CB63FD46FE2E1A5F751C510E219C1300B09", 16)
    s = int("83089E25E4FF47E1C47E76F6095F6C26DEABBCFFFBD3675DD2045FC50FDFC8D2", 16)


    valid = ecdsa.verify((r, s), teststr, pubkey, curve=curve.secp256k1)
    print("Verification: {0}\n".format("success" if valid else "failure"))

# execute main routine
if __name__ == "__main__":
    main()
