#!/usr/bin/env python3
# -*- coding: UTF-8 -*-

from os import urandom

from fastecdsa import curve, ecdsa, keys, util, point

# Generate private key
priv_key_bytes = urandom(32)
priv_key = int.from_bytes(priv_key_bytes, byteorder="big")

# Generate public key
pub_key = keys.get_public_key(priv_key, curve.secp256k1)


print ("AUFGABE 4.1:")
teststr = "Happy10thBirthdayBitcoin"
print(teststr)

r, s = ecdsa.sign(teststr, priv_key, curve=curve.secp256k1)
print("r: {0}".format(hex(r)).upper())
print("s: {0}".format(hex(s)).upper())

valid = ecdsa.verify((r, s), teststr, pub_key, curve=curve.secp256k1)
print("Verification: {0}\n".format("success" if valid else "failure"))



print("AUFGABE 4.2")
teststr = "Cryptography"
print(teststr)

pub_key_x = int("CC8184615FF303D5D632D1393B3F95577FC58551583233B852497B56FFD7F914", 16)
pub_key_y = int("1663A486591795A18F6C84335798434F1F55B47026BD28C64C44762C3BF5A259", 16)

pub_key = point.Point(pub_key_x, pub_key_y, curve=curve.secp256k1)
r = int("DCDB1D79D733CBF8A995C6A397FB9CB63FD46FE2E1A5F751C510E219C1300B09", 16)
s = int("83089E25E4FF47E1C47E76F6095F6C26DEABBCFFFBD3675DD2045FC50FDFC8D2", 16)

valid = ecdsa.verify((r, s), teststr, pub_key, curve=curve.secp256k1)
print("Verification: {0}\n".format("success" if valid else "failure"))
