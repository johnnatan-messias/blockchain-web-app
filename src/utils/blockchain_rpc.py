# -*- coding: utf-8 -*-
__author__ = "Johnnatan Messias"
__copyright__ = "Max Planck Institute for Software Systems (MPI-SWS"
__email__ = "johnme@mpi-sws.org"
__website__ = "http://johnnatan.me"
__status__ = "Done"

import json
import sys
import traceback
import urllib

import requests

if (sys.version_info[0] == 3):
    from urllib.parse import quote
else:
    from urllib import quote


# curl --user 'john:bitcoinjohnmejohnmpi' --data-binary '{"jsonrpc":"1.0","id":"curltext","method":"getmempoolinfo","params":[]}' -H 'content-type:text/plain;' http://127.0.0.1:8332
# curl --user 'john:bitcoinjohnmejohnmpi' --data-binary '{"jsonrpc":"1.0","id":"curltext","method":"getrawmempool","params":[true]}' -H 'content-type:text/plain;' http://127.0.0.1:8332
class BlockchainRPC:

    def __init__(self, auth, api_url='http://127.0.0.1:8332/', jsonrpc='2.0', rpc_id='BlockchainRPC-API-MPI'):
        self.__api_url = api_url
        self.__headers = {
            'Content_Type': 'application/json',
        }
        self.__auth = auth
        self.__jsonrpc = jsonrpc
        self.__rpc_id = rpc_id

    def getrawmempool(self, verbose=False):
        return self.get_response(method='getrawmempool', params=[verbose])

    def getmempoolinfo(self):
        return self.get_response(method='getmempoolinfo')

    def gettransaction(self, txid, include_watchonly=False):
        return self.get_response(method='gettransaction', params=[include_watchonly])

    def getdifficulty(self):
        return self.get_response(method='getdifficulty')

    def getblockchaininfo(self):
        return self.get_response(method='getblockchaininfo')

    def getblockcount(self):
        return self.get_response(method='getblockcount')

    def getblockhash(self, height):
        return self.get_response(method='getblockhash', params=[height])

    def getbestblockhash(self):
        return self.get_response(method='getbestblockhash')

    def getblock(self, header_hash, verbosity=1):
        return self.get_response(method='getblock', params=[header_hash, verbosity])

    def getblockheader(self, header_hash, in_json=True):
        return self.get_response(method='getblockheader', params=[header_hash, in_json])

    def getblock_by_height(self, height, verbosity=1):
        block_hash = self.getblockhash(height=height)['result']
        return self.getblock(header_hash=block_hash, verbosity=verbosity)

    def estimatesmartfee(self, nblocks):
        return self.get_response(method='estimatesmartfee', params=[nblocks])

    def getmempoolentry(self, txid):
        return self.get_response(method='getmempoolentry', params=[txid])

    def getpeerinfo(self):
        return self.get_response(method='getpeerinfo')

    def getconnectioncount(self):
        return self.get_response(method='getconnectioncount')

    def getrawtransaction(self, txid, verbosity=False):
        return self.get_response(method='getrawtransaction', params=[txid, verbosity])

    def getblockshash(self, heights):
        return map(self.getblockhash, heights)

    def getblocks(self, headers_hash, verbosity=1):
        return map(lambda header_hash: self.getblock(header_hash=header_hash, verbosity=verbosity), headers_hash)

    def getblocks_by_height(self, heights, verbosity=1):
        return map(lambda height: self.getblock_by_height(height, verbosity=verbosity), heights)

    def getblocktemplate(self):
        return self.get_response(method='getblocktemplate')

    def getmininginfo(self):
        return self.get_response(method='getmininginfo')

    def getdecodescript(self, hex_encoded):
        return self.get_response(method='decodescript', params=[hex_encoded])

    def getnetworkinfo(self):
        return self.get_response(method='getnetworkinfo')

    def get_response(self, method, params=[]):
        payload = {'jsonrpc': self.__jsonrpc, 'id': self.__rpc_id,
                   'method': method, 'params': params}
        ans = {}
        nerr = 3
        while nerr > 0:
            try:
                rq = requests.post(self.__api_url, headers=self.__headers,
                                   auth=self.__auth, json=payload, timeout=300)
                ans = rq.json()
                rq.connection.close()
                if ans is not None:
                    break
            except Exception as e:
                print('>>> Warning BlockchainRPC', str(e), method, str(params))
                print(traceback.print_exc())
            nerr -= 1
        return ans

    def getHeader(self):
        return self.headers

    def setHeader(self, header):
        self.headers = header


if __name__ == "__main__":
    from blockchain_rpc import BlockchainRPC
    auth = ('john', 'bitcoinjohnmejohnmpi')
    rpc = BlockchainRPC(auth=auth)
    mempool = rpc.getrawmempool(verbose=True)

    for tx in mempool['result']:
        print('>>> mempool', tx, mempool['result'][tx])
        break

    response = rpc.getmempoolinfo()
    print('>>> getmempoolinfo', response)

    # transaction = rpc.getrawtransaction(txid='cc59d2796185014e2e150d2119c606e6eb9cfe7f0d696c60b102921239a2fcb5', verbosity=True)
    # print('>>> transaction', transaction)
    print('>>> difficult', rpc.getdifficulty())
    print('>>> getblockchaininfo', json.dumps(
        rpc.getblockchaininfo(), indent=None))
    print('>>> getnetworkinfo', json.dumps(rpc.getnetworkinfo(), indent=None))
    print('>>> Mempool size', len(mempool['result']))
    # print('mempoolentry', rpc.getmempoolentry(txid=tx))
# 8a6d3accf6ee6fc7b5864074066d9a5e9db10b3af3cfa312473e0f03a168bfe7 {'size': 226, 'fee': 4.904e-05, 'modifiedfee': 4.904e-05, 'time': 1535835070, 'height': 539541, 'descendantcount': 1, 'descendantsize': 226, 'descendantfees': 4904, 'ancestorcount': 1, 'ancestorsize': 226, 'ancestorfees': 4904, 'wtxid': '8a6d3accf6ee6fc7b5864074066d9a5e9db10b3af3cfa312473e0f03a168bfe7', 'depends': []}
