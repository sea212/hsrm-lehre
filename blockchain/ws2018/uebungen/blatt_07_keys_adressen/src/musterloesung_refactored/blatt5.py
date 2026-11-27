#!/usr/bin/env python3
# -*- coding: UTF-8 -*-

"""
Kurs: Blockchain Technologien
Übungsblatt 05
Beschreibung: siehe Übungsblatt
Autor: Harald Heckmann 
"""

from os import urandom
import json
from fastecdsa import curve, ecdsa, keys, util, point


class KeyManager(object):

    # Init Keystore and select curve and bitlength
    def __init__(self, curve0=curve.secp256k1, bit_length=256):
        self.__keystore = dict() # name -> priv_key
        self._curve = curve0
        self._length = bit_length

    def __str__(self):
        return str(self.__keystore)
    
    # Generate a private key, store it in the keystore
    def generate_privkey(self, name):

        if (name in self.__keystore):
            raise NameError("Private key already tagged with ,,{0}''".format(name))

        # Generate private key
        priv_key_bytes = urandom(int(self._length / 8))

        # Save private key as number. We don't really care about the byteorder
        self.__keystore[name] = int.from_bytes(priv_key_bytes, byteorder="big")

    # Add private key with name to keystore dictionary 
    def add_privkey(self, name, key):

        if (name in self.__keystore):
            raise NameError("Private key already tagged with ,,{0}''".format(name))

        # check if private key has the correct bit length
        if (key.bit_length() > self._length):
            raise TypeError("Private key too short ({0} bits required)".format(
                                self._length))

        self.__keystore[name] = key


    # Get private key
    def get_privkey(self, name) -> int:
        if not (name in self.__keystore):
            raise NameError("No private key tagged with ,,{0}''".format(name))

        return self.__keystore[name]


    # Derive public key: (x,y) format
    # compression options: none (type Curve.Point), compressed, uncompressed
    def derive_pubkey(self, name, compression="none") -> str:

        if not (name in self.__keystore):
            raise NameError("No private key tagged with ,,{0}''".format(name))

        pubkey = keys.get_public_key(self.__keystore[name], self._curve)

        # get public key as Curve.Point
        if (compression == "none"):
            return pubkey

        # get uncompressed public key as string
        if (compression == "uncompressed"):
            return "04" + hex(pubkey.x).replace("0x", "").zfill(64) + hex(pubkey.y).replace("0x", "").zfill(64)

        # get compressed public key as string
        prefix = "02"

        if (pubkey.y & 1):
            prefix = "03"

        comp_pubkey = prefix + hex(pubkey.x).replace("0x", "").zfill(64)

        return comp_pubkey


    # Write keystore to file
    def write_keystore(self, path):

      with open(path, 'w') as keystore_file:
        keystore_file.write(json.dumps(self.__keystore))


    # Read keystore from file
    def read_keystore(self, path):

      with open(path, 'r') as keystore_file:
        keystore = json.load(keystore_file)
      self.__keystore = keystore

