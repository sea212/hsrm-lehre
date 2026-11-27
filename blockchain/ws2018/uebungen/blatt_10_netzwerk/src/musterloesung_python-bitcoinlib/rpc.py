import bitcoin
import bitcoin.rpc

bitcoin.SelectParams('testnet')

rpc_user = "hsrm_btc_node_user"
rpc_password = "hsrm_btc_node_password"

proxy = bitcoin.rpc.Proxy("http://%s:%s@62.75.187.182:18332" % (rpc_user, rpc_password))
block = proxy.getbestblockhash()
print(str(block.hex()))

