#from bitcoinlib import bitcoind
from bitcoinlib.services.bitcoind import BitcoindClient

with open("ser_transaction", 'r') as transaction_file:
  tx_ser = transaction_file.read()

print(str(tx_ser))

rpc_client = BitcoindClient(network = "testnet", base_url = "http://hsrm_btc_node_user:A6Qs)TCbsjQNs}\h@62.75.187.182:18332")

print(rpc_client.sendrawtransaction(tx_ser))
