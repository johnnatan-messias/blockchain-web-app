import pandas as pd
from gateways import RepositoryRDBMS
from utils import BlockchainRPC, LoggerFactory, Pool, Utils
from views import Data

data_structure = Data.Instance()
repository = RepositoryRDBMS.Instance()


class UpdateService:
    logger = LoggerFactory.get_logger("logger_service_mempool")

    def run(self):
        self.logger.info("Started Update Service")
        btc_estimatefee = dict()
        self.logger.info('Getting node data')
        mempool_data = self.get_node_data()
        self.logger.info('Getting btc_estimatefee')
        btc_estimatefee = self.get_btc_estimatefee()
        creation_time = Utils.get_datetime_utc()
        block_height = mempool_data['block_count']['result']
        mempool_stats = self.get_mempool_stats(
            mempool=mempool_data['mempool'], block_height=block_height)
        self.persist_data(mempool_data, mempool_stats,
                          btc_estimatefee, creation_time)
        self.logger.info("SUCESS: Started Update Service.")

    def __init__(self, auth, api_url):
        self.auth = auth
        self.api_url = api_url
        self.rpc = BlockchainRPC(auth=auth, api_url=api_url)
        self.nblocks = range(2, 351)

    def get_auth(self):
        return self.auth

    def get_node_data(self):
        return dict(
            mempool_info=self.rpc.getmempoolinfo(),
            mempool=self.rpc.getrawmempool(verbose=True),
            gbt=self.rpc.getblocktemplate(),
            block_count=self.rpc.getblockcount()
        )

    def get_btc_estimatefee(self):
        results = list()
        print('start get_btc_estimatefee')
        pool = Pool.Instance()
        self.logger.info(f"Pool ID: {pool.get_class_id()}")
        try:
            for nblock in self.nblocks:
                pool.add_task(self.rpc.estimatesmartfee, nblock)
        except Exception:
            self.logger.error('Exception', exc_info=True)
        pool.wait_completion()
        response = pool.get_results()
        for data in response:
            if 'result' in data:
                results.append(data['result'])
        if results:
            results = sorted(results, key=lambda e: e['blocks'])
        # pool.terminate()
        print('end get_btc_estimatefee')
        return results

    def persist_data(self, mempool_data, mempool_stats, btc_estimatefee, creation_time):
        block_height = mempool_data['block_count']['result']
        #print('persist_raw_mempool -- START')
        # repository.persist_raw_mempool(
        #    raw_mempool=mempool_data['mempool'], raw_mempool_info=mempool_data['mempool_info'],
        #    raw_gbt=mempool_data['gbt'], block_height=block_height, creation_time=creation_time
        #    )
        #print('persist_raw_mempool -- OK')
        print('persist_status_bucket -- START')
        repository.persist_status_bucket(
            tx_feerate_dist=mempool_stats['data_stats'], tx_day_dist=mempool_stats['dist_days'],
            block_height=block_height, creation_time=creation_time
        )
        print('persist_status_bucket -- OK')
        print('persist_status_feerate_dist -- START')
        repository.persist_status_feerate_dist(tx_info=mempool_stats['mempool_feerate_dist'],
                                               block_height=block_height, creation_time=creation_time)
        print('persist_status_feerate_dist -- OK')

        print('persist_btc_estimatefee -- START')
        repository.persist_btc_estimatefee(estimatefee=btc_estimatefee,
                                           block_height=block_height, creation_time=creation_time)
        print('persist_btc_estimatefee -- OK')

    def get_mempool_stats(self, mempool, block_height):
        mempool_df = Utils.prepare_data_from_mempool(
            raw_mempool=mempool['result'], block_height=block_height)

        mempool_tx_order = mempool_df[['tx_cumsize', 'feesize', 'fee', 'size',
                                       'tx_delay', 'tx_block_delay', 'txid', 'position']].to_dict(orient='list')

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
