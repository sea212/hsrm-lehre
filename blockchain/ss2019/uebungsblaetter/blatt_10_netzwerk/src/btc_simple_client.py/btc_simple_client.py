import socket
import time
import hashlib
from random import randint

# Setup and connect socket to bitcoin node
host = 'thorstenknoll.de'
port = 18333
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((host,port))

# Setup stream for receiving
stream = sock.makefile('rb', None)

# Magic number testnet
magic_testnet = b'\x0b\x11\x09\x07'

# Version payload
command = b'version\x00\x00\x00\x00\x00'

version = 70015
timestamp = int(time.time())

services_receiver= 0
ip_receiver = b'\x00\x00\x00\x00'
port_receiver = 18333

services_sender = 0
ip_sender = b'\x00\x00\x00\x00'
port_sender = 18333

nonce = randint(0,2**64)
user_agent = b'\x00'
latest_block = 0
relay = b'\x00'

# Serialize version message
ver_ser = version.to_bytes(4, 'little')
ver_ser += services_receiver.to_bytes(8, 'little')
ver_ser += timestamp.to_bytes(8, 'little')
ver_ser += services_receiver.to_bytes(8, 'little')
ver_ser += b'\x00' * 10 + b'\xff\xff' + ip_receiver
ver_ser += port_receiver.to_bytes(2, 'little')
ver_ser += services_sender.to_bytes(8, 'little')
ver_ser += b'\x00' * 10 + b'\xff\xff' + ip_sender
ver_ser += port_sender.to_bytes(2, 'little')
ver_ser += nonce.to_bytes(8, 'little')
ver_ser += user_agent
ver_ser += latest_block.to_bytes(4, 'little')
ver_ser += relay

# Serialize network message
net_ser = magic_testnet
net_ser += command
net_ser += len(ver_ser).to_bytes(4, 'little')
h1 = hashlib.sha256(ver_ser)
h2 = hashlib.sha256(h1.digest())
checksum = h2.digest()[:4]
net_ser += checksum
net_ser += ver_ser

# Send the serialized network message with payload: version
sock.sendall(net_ser)
print('------------------------------------------------------')
print('Gesendete Netzwerk Nachricht (Nachrichtentyp: version)')
print(net_ser)
print('------------------------------------------------------')

# Receive network messages in chunks of 20 bytes and print them
while True:
    new_msg = stream.read(20)
    if not (new_msg == b''):
        print(new_msg)

