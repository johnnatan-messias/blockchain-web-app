import pandas as pd
from gateways import RepositoryRDBMS
from utils import BlockchainRPC, LoggerFactory, Utils
from views import Data

data_structure = Data.Instance()
repository = RepositoryRDBMS.Instance()


class MempoolService:

    logger = LoggerFactory.get_logger("logger_service_mempool")

    def run(self):
        self.logger.info("Started Mempool Service.")
        data = self.get_stats()
        data_structure.set_data(data)
        self.logger.info("SUCESS: Started Mempool Service.")

    def __init__(self, auth, api_url):
        self.auth = auth
        self.api_url = api_url
        self.rpc = BlockchainRPC(auth=auth, api_url=api_url)
        print('>>> Node connected', self.rpc.getmempoolinfo())

    def get_auth(self):
        return self.auth

    def get_mempool_transactions(self, verbose=True):
        return self.rpc.getrawmempool(verbose=verbose)

    def get_mempool_info(self):
        return self.rpc.getmempoolinfo()

    def get_stats(self):
        data_json = {}
        mempool = self.get_mempool_transactions()

        mempool_df = Utils.prepare_data_from_mempool(
            raw_mempool=mempool['result'])
        mempool_df.to_sql()

        data_json.update(self.get_mempool_stats(mempool_df=mempool_df))

        return data_json

    def get_mempool_stats(self, mempool_df):
        mempool_tx_order = mempool_df[[
            'tx_cumsize', 'feesize', 'fee', 'size', 'tx_delay', 'txid', 'position']].values.tolist()

        feesize = pd.cut(mempool_df['feesize'], bins=list(
            range(153)) + [float('inf')], include_lowest=True, right=False)
        feesize = feesize.value_counts()
        feesize.sort_index(inplace=True, ascending=False)
        data_stats = {'names': list(map(str, feesize.index.tolist())),
                      'values_feesize': feesize.values.tolist(), 'ntx': mempool_df.shape[0],
                      'mempool_size': (mempool_df['size'].sum()/1000).round(2)}

        mempool_df['size'] = (mempool_df['size']/1000)

        mp_time = mempool_df[['datetime', 'size']]

        mp_time.set_index('datetime', inplace=True)
        mp_stats = mp_time.resample('D').aggregate({'size': ['count', 'sum']})

        dates = pd.date_range(start=mp_stats.index.date.max(
        ) - pd.Timedelta('14D'), end=mp_stats.index.date.max())
        names = list()
        values_n_tx = list()
        values_size_tx = list()
        for d in dates:
            d = str(d.date())
            names.append(d)
            if not d in mp_stats.index:
                values_n_tx.append(0)
                values_size_tx.append(0)
            else:
                values_n_tx.append(int(mp_stats['size']['count'][d]))
                values_size_tx.append(
                    round(float(mp_stats['size']['sum'][d]), 2))
        data = {'data_stats': data_stats, 'dist_days': {'names': names, 'n_tx_per_day': values_n_tx,
                                                        'size_tx_per_day': values_size_tx}, 'mempool_feerate_dist': mempool_tx_order}
        return data
