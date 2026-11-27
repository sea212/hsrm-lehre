from math import ceil, log

from bitcoinrpc.authproxy import AuthServiceProxy, JSONRPCException

from merkle import MerkleTree, bin_double_sha256, bin_to_hex_reversed


# returns the merkle path of a node given his index and the total node count
def get_merkle_path(node_count, child_index):
    tree_height = int(ceil(log(node_count, 2)))
    path = []

    for i in range(tree_height):
        path.append(child_index)
        child_index = child_index // 2

    return path


# returns a list containing the block header and a list of nodes 
# which are required for a merkle proof
# return:
''' 
[
    block_header, 
    [
        {"pos": "position of the tx_0", "tx": "hash of the tx_0"},
        ...
        {"pos": "position of the tx_n", "tx": "hash of the tx_n"}
    ]
]     
'''
def get_proof_list(rpc, txid):
    # get tx info, get the block and the block header containing this tx
    encoded_tx = rpc.getrawtransaction(txid, True)
    blockheader = rpc.getblockheader(encoded_tx["blockhash"])
    block = rpc.getblock(encoded_tx["blockhash"], True)

    # create merkle trie and get merkle path
    merkle_trie = MerkleTree(block["tx"])
    trie_size = 0

    for row in merkle_trie.rows:
        trie_size += len(row)

    for index, tx in filter(lambda t: t[1] == txid, enumerate(block["tx"])):
        tx_index = index

    merkle_path = get_merkle_path(trie_size, tx_index)

    if (merkle_path[0] & 1):
        merkle_proof = [{"pos": "R", "node":merkle_trie.get(0, merkle_path[0])}]
    else:
        merkle_proof = [{"pos": "L", "node":merkle_trie.get(0, merkle_path[0])}]

    # create list containing the hashes required for the merkle proof
    for i in range(int(log(trie_size, 2))):
        if (len(merkle_trie.rows[i]) & 1): pass
        
        if merkle_path[i] & 1:
            pos = "L"
            idx = merkle_path[i] - 1
        else:
            pos = "R"
            idx = merkle_path[i] + 1

        merkle_proof.append({"pos":pos, "node":merkle_trie.get(i, idx)})

    return [blockheader, merkle_proof]

# this functions fetches a block header and the path required to execute
# the merkle proof. If the merkle proof succeeds, it returns true.
def isTransactionIncluded(rpc, txid):
    proof_list = get_proof_list(rpc, "94555e7ccf184924c71664edaf7e9488167388e704b5c32eb6b277f3c7e577f6")

    root_from_header = proof_list[0]["merkleroot"]
    print("Merkle root from BLOCK HEADER: {}".format(root_from_header))
    
    result = proof_list[1][0]["node"]

    for item in proof_list[1][1:]:
        if item["pos"] == "R":
            result = bin_double_sha256(result + item["node"])
        else:
            result = bin_double_sha256(item["node"] + result)

    root_from_own_proof = bin_to_hex_reversed(result)

    # python2 and python3 compatiblity
    if isinstance(root_from_own_proof, bytes):
        root_from_own_proof = root_from_own_proof.decode("utf-8")

    print("Merkle root from OWN PROOF: {}".format(root_from_own_proof))

    return root_from_header == root_from_own_proof



def main():
    rpc_user = "hsrm_btc_node_user"
    rpc_password = "hsrm_btc_node_password"

    # establish rpc connection to local node
    rpc = AuthServiceProxy("http://%s:%s@127.0.0.1:18332" % (rpc_user, rpc_password))
    txid = "94555e7ccf184924c71664edaf7e9488167388e704b5c32eb6b277f3c7e577f6"

    if isTransactionIncluded(rpc, txid):
        print("Merkle proof succeeded")
    else:
        print("Merkle proof failed")

if __name__ == "__main__":
    main()
