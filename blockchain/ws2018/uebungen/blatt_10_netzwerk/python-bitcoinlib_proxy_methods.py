class Proxy(BaseProxy):

    def __init__(self, service_url=None, service_port=None, btc_conf_file=None, timeout=DEFAULT_HTTP_TIMEOUT, **kwargs)

    def call(self, service_name, *args)

    def dumpprivkey(self, addr)

    def fundrawtransaction(self, tx, include_watching=False)

    def generate(self, numblocks)

    def getaccountaddress(self, account=None)

    def getbalance(self, account='*', minconf=1, include_watchonly=False)

    def getbestblockhash(self)

    def getblockheader(self, block_hash, verbose=False)

    def getblock(self, block_hash)

    def getblockcount(self)

    def getblockhash(self, height)

    def getinfo(self)

    def getmininginfo(self)

    def getnewaddress(self, account=None)

    def getrawchangeaddress(self)

    def getrawmempool(self, verbose=False)

    def getrawtransaction(self, txid, verbose=False)

    def getreceivedbyaddress(self, addr, minconf=1)

    def gettransaction(self, txid)

    def gettxout(self, outpoint, includemempool=True)

    def importaddress(self, addr, label='', rescan=True)

    def listunspent(self, minconf=0, maxconf=9999999, addrs=None)

    def lockunspent(self, unlock, outpoints)

    def sendrawtransaction(self, tx, allowhighfees=False)

    def sendmany(self, fromaccount, payments, minconf=1, comment='', subtractfeefromamount=[])

    def sendtoaddress(self, addr, amount, comment='', commentto='', subtractfeefromamount=False)

    def signrawtransaction(self, tx, *args)

    def submitblock(self, block, params=None)

    def validateaddress(self, address)

    def unlockwallet(self, password, timeout=60)

    def _addnode(self, node, arg)

    def addnode(self, node)

    def addnodeonetry(self, node)

    def removenode(self, node)

