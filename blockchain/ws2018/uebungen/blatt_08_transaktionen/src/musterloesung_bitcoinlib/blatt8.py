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
txid_to_spend = "29034b1e1ecafa5eda49415336864382e72895efd6eebcd3c2e70c79fa30a917"

# UTXO index from the UTXO in txid_to_spend
utxo_index = 1

# Amount of bitcoins (in satoshis) in the UTXO
utxo_value = btc_to_satoshi(0.00017)

# Add a new input to the empty transaction
tx.add_input(prev_hash = txid_to_spend, output_n = utxo_index, value = utxo_value)

# ----------------------------------------------------
# Build two transaction outputs:
# 1. For transfering bitcoin to an other address
# 2. For changemoney to your own address
# ----------------------------------------------------
# The transaction fee is (utxo_value - transfer_value - change_value) = 0.0001
transfer_value = btc_to_satoshi(0.00015)
change_value   = btc_to_satoshi(0.00001)

# The addresses to sent bitcoin to:
transfer_address = "mscyU7oc8sa1rwK3xFCL6wbU7iLbVGV4Em"
change_address   = "n4Nkf3M3vbozsYCVsGjNM4Sy1DysK2yFgj"

# Add two new outputs to the transaction
tx.add_output(value = transfer_value, address = transfer_address)
tx.add_output(value = change_value,   address = change_address)

# ----------------------------------------------------
# Sign the transaction input with the fitting privkey
# ----------------------------------------------------
privkey = 33081662249327549517603098910472541166202240314513030061621301221157676665788
print("Count of signed inputs: " + str(tx.sign(privkey)))

# ----------------------------------------------------
# Update the transaction (size and values)
# ----------------------------------------------------
tx.estimate_size()
tx.update_totals()
tx.verify()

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



