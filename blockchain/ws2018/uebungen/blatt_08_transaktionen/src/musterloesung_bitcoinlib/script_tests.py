from pprint import pprint
from bitcoinlib.transactions import *

script = '6a20985f23805edd2938e5bd9f744d36ccb8be643de00b369b901ae0b3fea911a1dd'
script_dict = script_deserialize(script)
pprint(script_dict)
pprint(script_to_string(script))
