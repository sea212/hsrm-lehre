#from bitcoinlib import bitcoind
from bitcoinlib.services.bitcoind import BitcoindClient

with open("ser_transaction", 'r') as transaction_file:
  tx_ser = transaction_file.read()

print(str(tx_ser))

rpc_client = BitcoindClient(network = "testnet", base_url = "http://lndNode:7nDd81hKlEv37JKlaUhfpWwXHBb5d87@217.172.178.44:18332")

print(rpc_client.sendrawtransaction(tx_ser))
