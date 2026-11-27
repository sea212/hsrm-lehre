from bitcoinlib import transactions
from math import floor

# Helper function to calculate satoshi values from bitcoin values
def btc_to_satoshi(val):
    return int(floor(val * 10**8))

# Create an empty transaction for use in the testnet
tx = transactions.Transaction(network = 'testnet')

# ----------------------------------------------------
# Build the transaction input:
# ----------------------------------------------------

# Transaction-hash (Tx_id) containing an UTXO to spent
txid_to_spend = "c8975c9b752d59db01b0a167760a939f07e1501d93af53d1b8bc7dfa7a67cc02"

# UTXO index from the UTXO in txid_to_spend
utxo_index = 2

# Amount of bitcoins (in satoshis) in the UTXO
utxo_value = btc_to_satoshi(0.0016)

# Add a new input to the empty transaction
tx.add_input(prev_hash = txid_to_spend, output_n = utxo_index, value = utxo_value)

# ----------------------------------------------------
# Build two transaction outputs:
# 1. For transfering bitcoin to an other address
# 2. For changemoney to your own address
# ----------------------------------------------------
# The transaction fee is = (utxo_value - transfer_value - change_value) // in this example = 0.0001 btc
transfer_value = btc_to_satoshi(0.0015)
change_value   = btc_to_satoshi(0.00005)

# The addresses to sent bitcoin to:
transfer_address = "mscyU7oc8sa1rwK3xFCL6wbU7iLbVGV4Em"
change_address   = "n4Nkf3M3vbozsYCVsGjNM4Sy1DysK2yFgj"

# Add two new outputs to the transaction
tx.add_output(value = transfer_value, address = transfer_address)
tx.add_output(value = change_value,   address = change_address)

# ----------------------------------------------------
# Sign the transaction input with the fitting privkey
# ----------------------------------------------------
privkey = int("49238eaae6d59045e07e10fce9c2b2f0d27441bd1d205ca13e63573765da4bbc", 16)
print("Count of signed inputs: " + str(tx.sign(privkey)))

# ----------------------------------------------------
# Update the transaction (size and values)
# ----------------------------------------------------
tx.estimate_size()
tx.update_totals()

# ----------------------------------------------------
# Print info about complete transaction
# ----------------------------------------------------
tx.info()

# ----------------------------------------------------
# Serialize transaction and print it
# ----------------------------------------------------
tx_ser = tx.raw().hex()
print("Serialized transaction: " + str(tx_ser))

# ----------------------------------------------------
# Write serialized transaction to file "ser_transaction"
# ----------------------------------------------------
with open("ser_transaction", 'w') as transaction_file:
  transaction_file.write(tx_ser)



