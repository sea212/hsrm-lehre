# -*- coding: utf-8 -*- 

from math import floor

from pybitcoin.transactions.network import sign_all_unsigned_inputs
from pybitcoin.transactions.scripts import script_to_hex
from pybitcoin.transactions.serialize import serialize_transaction

PRIV_KEY = "eb4a8da86af678abeaa4a02f7e7d4c1cd637e1ac0b415e88586f0888250ae23701"

def btc_to_satoshi(val):
    return int(floor(val * 10**8))

def main():
    tx_id = "c52d680c87e3b0a246027f6308ee9ac84813040953b7466740fbaab4acbb17d1"
    output_idx = 2

    lock_script_1 = "OP_DUP OP_HASH160 2eaf425100889dc7a66196437319e8bb455c8d2f OP_EQUALVERIFY OP_CHECKSIG"
    lock_script_2 = "OP_RETURN 426c6f636b636861696e2d546563686e6f6c6f6769656e204853524d2057532031382f3139"
    lock_script_3 = "OP_DUP OP_HASH160 6eb8cb1fb4ef76a61d9afe3ff45eb3f6d4423596 OP_EQUALVERIFY OP_CHECKSIG"

    # definiere inputs der Transaktion
    # sequence kann hier ausgelassen werden, die Bibliothek macht das automatisch
    inputs = [{"transaction_hash":tx_id, "output_index":output_idx, "sequence":0xFFFFFFFF}]

    # definiere outputs der Transaktion
    # value beim letzten input entspricht gesamt_guthaben - bereits_ausgegeben - gebühren (sehr hoch, damit schnell ausgeführt)
    outputs  = [{"value":btc_to_satoshi(0.485), "script_hex":script_to_hex(lock_script_1)},
                {"value":0, "script_hex":script_to_hex(lock_script_2)},
                {"value":btc_to_satoshi(0.485 - 0.01 - 0.02), "script_hex":script_to_hex(lock_script_3)}]

    # transaktion serializieren
    unsigned_tx = serialize_transaction(inputs, outputs)

    # transaktion signieren
    signed_tx = sign_all_unsigned_inputs(PRIV_KEY, unsigned_tx)
    print(signed_tx)


# execute main routine
if __name__ == "__main__":
    main()
