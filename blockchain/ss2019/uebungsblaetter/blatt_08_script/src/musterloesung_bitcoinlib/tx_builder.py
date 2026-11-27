from bitcoinlib.services.bitcoind import BitcoindClient
from bitcoinlib.transactions import Transaction
from math import floor
from os import system

class Txbuilder:

  def __init__(self):
    self.priv_key = None
    self.tx = Transaction(network = 'testnet')
    self.tx_ser = None
    self.tx_inputs_count = 0

  def add_input(self, txid_to_spend, utxo_index, utxo_value):
    utxo_value_sat = self.btc_to_satoshi(utxo_value)
    self.tx.add_input(prev_hash = txid_to_spend, output_n = utxo_index, value = utxo_value_sat)
    self.tx_inputs_count += 1

  def add_output(self, output_value, output_address):
    output_value_sat = self.btc_to_satoshi(output_value)
    self.tx.add_output(value = output_value_sat, address = output_address)

  def add_output_nulldata(self, output_value, lock_script):
    output_value_sat = self.btc_to_satoshi(output_value)
    self.tx.add_output(value = output_value_sat, lock_script = lock_script)

  def set_priv_key(self, priv_key):
    self.priv_key = priv_key

  def sign(self):
    count = 0
    for i in range(self.tx_inputs_count):
        self.tx.sign(self.priv_key, tid = i)
        count += 1
    return count

  def verify(self):
    return self.tx.verify()

  def update(self):
    self.tx.estimate_size()
    self.tx.update_totals()

  def serialize(self):
    self.tx_ser = self.tx.raw().hex()

  def print_tx(self):
    self.tx.info()

  def get_tx_ser(self):
    return self.tx_ser

  def write_tx_to_file(self, path):
    with open(path, 'w') as transaction_file:
      transaction_file.write(tx_ser)

  def send_tx(self):
    rpc_client = BitcoindClient(network = "testnet", base_url = "http://lndNode:7nDd81hKlEv37JKlaUhfpWwXHBb5d87@217.172.178.44:18332")
    rpc_client.sendrawtransaction(self.tx_ser)

  # Helper function to calculate satoshi values from bitcoin values
  def btc_to_satoshi(self, val):
    return int(floor(val * 10**8))


def main():

  tb = Txbuilder()

  while (True):

    system('clear')
    print("Transaction Builder (Testnet)")
    print("-------------------------------------------------------------")
    print("1. Set private key")
    print("2. Add input")
    print("3. Add output")
    print("4. Sign transaction")
    print("5. Update transaction")
    print("6. Verify signatures")
    print("7. Serialize transaction")
    print("8. Print transcation (JSON)")
    print("9. Send transaction")
    print("-------------------------------------------------------------")
    choice = input("Enter a number from the menu: ")

    if (choice == "1"):
      system('clear')
      print("Transaction Builder (Testnet)")
      print("-------------------------------------------------------------")
      priv_key_hex = input("Enter private key (Hex-String): ")
      priv_key_int = int(priv_key_hex, 16)
      tb.set_priv_key(priv_key_int)

    if (choice == "2"):
      system('clear')
      print("Transaction Builder (Testnet)")
      print("-------------------------------------------------------------")
      print("Add a new input to the transaction")
      tx_id = input("Enter TX_ID (Hex-String): ")
      utxo_index = input("UTXO index: ")
      utxo_value = input("UTXO value (in BTC): ")
      tb.add_input(tx_id, int(utxo_index, 10), float(utxo_value))

    if (choice == "3"):
      system('clear')
      print("Transaction Builder (Testnet)")
      print("-------------------------------------------------------------")
      print("Add a new output to the transaction")
      print("1. Use a standard PKH script")
      print("2. Use a NULLDATA script")
      script_choice = input("Enter a number from the menu: ")
      if (script_choice == "1"):
        address = input("Address to send to: ")
        amount = input("Amount to send: ")
        tb.add_output(float(amount), address)
      if (script_choice == "2"):
        custom_text = input("Text to put on the chain: ")
        bytes_text = str.encode(custom_text)
        lock_script = b'\x6a' + b' ' + bytes_text
        amount = input("Amount to send: ")
        tb.add_output_nulldata(float(amount), lock_script = lock_script)
        

    if (choice == "4"):
      system('clear')
      print("Transaction Builder (Testnet)")
      print("-------------------------------------------------------------")
      count = tb.sign()
      print(str(count) + " inputs signed.")
      input("Press Enter")

    if (choice == "5"):
      system('clear')
      print("Transaction Builder (Testnet)")
      print("-------------------------------------------------------------")
      tb.update()
      print("Transaction updated.")
      input("Press Enter")

    if (choice == "6"):
      system('clear')
      print("Transaction Builder (Testnet)")
      print("-------------------------------------------------------------")
      if (tb.verify()):
        print("Verification success")
      else:
        print("Verification failed")
      input("Press Enter")

    if (choice == "7"):
      system('clear')
      print("Transaction Builder (Testnet)")
      print("-------------------------------------------------------------")
      tb.serialize()
      print("Transaction serialized:")
      print(str(tb.get_tx_ser()))
      input("Press Enter")
      
    if (choice == "8"):
      system('clear')
      print("Transaction Builder (Testnet)")
      print("-------------------------------------------------------------")
      tb.print_tx()
      input("Press Enter")

    if (choice == "9"):
      system('clear')
      print("Transaction Builder (Testnet)")
      print("-------------------------------------------------------------")
      tb.send_tx()
      print("Transaction sent")
      input("Press Enter")


# execute main routine
if __name__ == "__main__":
    main()

