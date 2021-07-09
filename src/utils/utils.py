import traceback
from datetime import datetime

import pandas as pd
import pytz


class Utils:

    @staticmethod
    def CFeeRate(nFeePaid, nBytes, in_sat=True):
        nSize = pd.np.int64(nBytes)
        if not in_sat:
            nFeePaid = 1e8 * nFeePaid
        nSatoshisPerK = nFeePaid * 1000 / nSize
        return pd.np.int64(nSatoshisPerK)

    @staticmethod
    def prepare_data_from_mempool(raw_mempool, block_height):
        mempool_df = pd.DataFrame.from_dict(raw_mempool, orient='index')
        mempool_df = mempool_df.reset_index().rename(columns={'index': 'txid'})
        mempool_df.drop(columns='fees', axis=1, inplace=True)
        mempool_df['datetime'] = pd.to_datetime(mempool_df['time'], unit='s')
        mempool_df['tx_delay'] = (pd.datetime.utcnow(
        ) - mempool_df['datetime']).dt.total_seconds()
        mempool_df['tx_block_delay'] = block_height - mempool_df['height']
        mempool_df['fee'] = mempool_df['fee'] * 1e8
        mempool_df['feerate'] = mempool_df.apply(
            lambda x: Utils.CFeeRate(x['fee'], x['size'], in_sat=True), axis=1)
        mempool_df['feesize'] = mempool_df['fee']/mempool_df['size']
        mempool_df['feerate_ancestor'] = mempool_df.apply(lambda x: Utils.CFeeRate(
            x['ancestorfees'], x['ancestorsize'], in_sat=False), axis=1)

        mempool_df = Utils.select_transactions(mempool_df)
        mempool_df = mempool_df.reset_index().rename(columns={'index': 'txid'})

        return mempool_df

    @staticmethod
    def get_depends(mempool_df, tx):
        depends = mempool_df.loc[tx]['depends']
        if not depends:
            return [mempool_df.loc[tx]]
        l = list()
        for depend in depends:
            l += Utils.get_depends(mempool_df, depend)
        l.append(mempool_df.loc[tx])
        return l

    @staticmethod
    def select_transactions(mempool_df):
        try:
            nConsecutiveFailed = 0
            selected_txs = list()
            already_inserted = set()

            mempool_df.sort_values(by='feerate_ancestor',
                                   ascending=False, inplace=True)
            mempool_df.set_index('txid', inplace=True)
            for txid, values in mempool_df.iterrows():
                valid_transactions = list()
                for valid in Utils.get_depends(mempool_df, txid):
                    # and valid['ancestorcount'] <= 25:
                    if valid.name not in already_inserted:
                        valid_transactions.append(valid)

                for valid in valid_transactions:
                    if valid.name not in already_inserted:
                        selected_txs.append(valid)
                        already_inserted.add(valid.name)

            selected_txs = pd.DataFrame(selected_txs)
            selected_txs.reset_index(inplace=True)

            selected_txs['position'] = selected_txs.index + 1
            selected_txs['tx_cumsize'] = (selected_txs['size']/1000).cumsum()
        except Exception as e:
            print(traceback.print_exc())
            print(e)

        return selected_txs

    @staticmethod
    def get_datetime_utc():
        return datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
