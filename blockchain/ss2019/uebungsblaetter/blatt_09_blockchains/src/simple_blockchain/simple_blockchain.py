import pickle
import hashlib
import csv

class Block():

    def __init__(self, lastblockhash):
        self.lastblockhash = lastblockhash
        self.nonce = 0
        self.tx_list = []

    def __str__(self):
        result = "---------------------------------------------------\n"
        result += "Last Blockhash: " + str(self.lastblockhash) + "\n"
        result += "This Blockhash: " + str(self.get_hash()) + "\n"
        result += "Difficulty target:   " + str(hex(difficulty[0] * 10**difficulty[1])[2:]) + "\n"
        result += "Nonce         : " + str(self.nonce) + "\n"
        result += "Transaktionen :\n"
        for tx in self.tx_list:
            result += str(tx[0]) + ", " + str(tx[1]) + ", " + str(tx[2]) + "\n"
        return result

    def increase_nonce(self):
        self.nonce = self.nonce + 1

    def append_tx(self, tx):
        self.tx_list.append(tx)

    def find_valid_hash(self, difficulty):
        while(True):
            serialized_tx = pickle.dumps(self)
            hash_candidate = hashlib.sha256(serialized_tx).digest()
            hash_candidate_int = int.from_bytes(hash_candidate,'big')
            difficulty_int = difficulty[0] * 10**difficulty[1]
            if (hash_candidate_int <= difficulty_int):
                return
            else:
                self.increase_nonce()

    def get_hash(self):
        serialized_tx = pickle.dumps(self)
        blockhash = hashlib.sha256(serialized_tx).hexdigest()
        return blockhash

class Blockchain():

    def __init__(self, difficulty, blocksize):
        self.chain = []
        self.mempool = []
        self.difficulty = difficulty
        self.blocksize = blocksize
        self.build_genesisblock()

    def build_genesisblock(self):
        genesis_block = Block("0")
        genesis_block.append_tx(['genesis','block',0])
        genesis_block.find_valid_hash(self.difficulty)
        self.chain.append(genesis_block)
        print(genesis_block)

    def read_csv(self, filename):
        with open(filename) as csvfile:
            csvdata = csv.reader(csvfile)
            for row in csvdata:
                row_list = [row[0],row[1],row[2]]
                self.mempool.append(row_list)

    def build_blockchain(self):
        self.read_csv('buchhaltung.csv')
        lastblockhash = self.chain[0].get_hash()
        for i,tx in enumerate(self.mempool):
            if ((i%self.blocksize == 0) and (len(self.mempool) > i+(self.blocksize-1))):
                new_block = Block(lastblockhash)
                for j in range(self.blocksize):
                    new_block.append_tx(self.mempool[i+j])
                new_block.find_valid_hash(self.difficulty)
                lastblockhash = new_block.get_hash()
                print(new_block)

difficulty = [7, 70]    # Diff-target = difficulty[0] * 10**difficulty[1]
blocksize = 2           # Number of Tx in a single block
bc = Blockchain(difficulty, blocksize)
bc.build_blockchain()
