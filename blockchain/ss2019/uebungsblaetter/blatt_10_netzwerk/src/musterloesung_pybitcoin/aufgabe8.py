from time import localtime, sleep, strftime

from bitcoinrpc.authproxy import AuthServiceProxy, JSONRPCException

rpc_user = "hsrm_btc_node_user"
rpc_password = "A6Qs)TCbsjQNs}\h"

def main():
    # establish rpc connection to local node
    rpc = AuthServiceProxy("http://%s:%s@62.75.187.182:18332" % (rpc_user, rpc_password))

    # read signed tx hash
    # with open("./signed_tx.txt", "r") as f:
    #    tx_signed = f.read().replace("\n", "")

    #print(tx_signed)
    '''
    # Get networkinfo and print some details
    networkinfo = rpc.getnetworkinfo()
    print("Bitcoin Core Client stats:\n" \
          "  Version          : {}\n" \
          "  Subversion       : {}\n" \
          "  Protocolversion  : {}\n" \
          "  Connected peers  : {}\n"
          .format(networkinfo["version"], networkinfo["subversion"], \
                   networkinfo["protocolversion"], networkinfo["connections"]))

    # Get info about the peers, print more details about the first peer
    peerinfo = rpc.getpeerinfo()
    print("Peer details (index 0):\n" \
          "  IP-Address     : {}\n" \
          "  Bytes received : {}\n" \
          "  Bytes sent     : {}\n"
          .format(peerinfo[0]["addr"], peerinfo[0]["bytesrecv"], \
                  peerinfo[0]["bytessent"]))
    '''

    tx_signed = "0100000001235967bb42814de68534bff36397de521fc6bce9545784fdaec429e130509a2c010000006a47304402206f39b9f576f463023f5904acabf35626be9c9615f46a770692e65e105cb8346902200281255ae0be0e901e44c704fe9ab8be01908e71d5cb307e32dfa56c44c0d6890121034fdcfbd8926eb4a81993b3343cbb8adad4352e1249edae7b650efd5c376e7188ffffffff02f0490200000000001976a91484c4fc1a907d79fba41a3f5dee8617304c0b7c6b88ac409c0000000000001976a914fabdd9acd2998aefcad6db7a78a3a50d3d43877f88ac00000000"

    # Send TX
    txid = rpc.sendrawtransaction(tx_signed, True)
    print("Transaction successfully broadcasted.\n txid: {}\n".format(txid))
    confirmations = 0

    # Get info about confirmations repeatedly
    while (confirmations < 1):
        txinfo = rpc.getrawtransaction(txid, True)
        time = strftime("%a, %d %b %Y %H:%M:%S", localtime())
        
        if "confirmations" in txinfo:
            confirmations = txinfo["confirmations"]

        print("[{}] {} Confirmations".format(time, confirmations))
        sleep(15)
        

if __name__ == "__main__":
    main()
