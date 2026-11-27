#!/usr/bin/env python3
# -*- coding: UTF-8 -*-

from hashlib import sha256
from math import ceil


class Mnemonic(object):
    def __init__(self, dictionary="./english.txt"):
        self.dictionary = dict()

        # read dictionary file and save dict as word:line-1 mappings
        with open(dictionary) as d:
            c = 0

            for line in d:
                self.dictionary[line.replace("\n", "")] = c
                c += 1

        # create array where each line-1 item represents the word
        self.dictionary_rev = list(self.dictionary.keys())

    # Create a number from the mnemonic using the BIP39 standard.
    # It also verifies the checksum
    def convertBip39Mnemonic(self, mnemonic) -> int:
        c = 0
        result = ""
        word_list = mnemonic.lower().split(" ")
        #word_list.reverse()

        if not (11 < len(word_list) < 25 and not len(word_list) % 3):
            raise RuntimeError("Invalid BIP39 mnemonic: Wrong word count")


        # convert BIP39 mnemonic
        for word in word_list:
            if not (word in self.dictionary):
                raise RuntimeError("Invalid BIP39 mnemonic: Unknown word \"{0}\""
                                    .format(word))

            # add words, keep leading zeros
            result += format(self.dictionary[word], "011b")

        #print(result)

        # split checksum and number
        csbits = (len(word_list) * 11) % 32
        cs = result[-csbits:]
        #print(cs)
        result = result[:-csbits]
        #print(cs)
        #print(result)

        # create checksum
        result_bytes = int(result, 2).to_bytes(ceil(len(result)/8), "big")
        csum = format(sha256(result_bytes).digest()[0], "08b")[:csbits]
        
        print(cs)
        print(csum)
        assert(csum == cs)

        return int(result, 2)

def main():
    mne = Mnemonic()
    print(hex(mne.convertBip39Mnemonic("cage legal winner doctor letter wave worth thank zoo advice amount abandon")))

if __name__ == "__main__":
    main()
