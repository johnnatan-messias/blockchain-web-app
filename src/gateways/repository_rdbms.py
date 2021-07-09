import json
import traceback

import psycopg2
from psycopg2.extras import execute_batch
from utils import LoggerFactory
from utils.application_paths import ApplicationPaths
from utils.singleton import Singleton

logger = LoggerFactory.get_logger("logger_repository")

table_mempool_raw_data = 'blockchain_mempool_raw_data'
table_mempool_status_time_dist = 'blockchain_mempool_status_time_dist'
table_mempool_status_feerate_dist = 'blockchain_mempool_status_feerate_dist'
table_mempool_status_bucket = 'blockchain_mempool_status_bucket'
table_mempool_btc_estimatefee = 'blockchain_mempool_btc_estimatefee'

mempool_raw_data_keys = {'raw_mempool': '%s::JSONB', 'raw_mempool_info': '%s::JSONB',
                         'raw_gbt': '%s::JSONB', 'block_height': '%s::INT', 'creation_time': '%s::TIMESTAMP'}
mempool_status_time_dist_keys = {'tx_unconfirmed': '%s::JSONB', 'tx_size': '%s::JSONB',
                                 'tx_fee': '%s::JSONB', 'tx_delay': '%s::JSONB',
                                 'block_height': '%s::INT', 'creation_time': '%s::TIMESTAMP'}
mempool_status_feerate_dist_keys = {
    'tx_info': '%s::JSONB', 'block_height': '%s::INT', 'creation_time': '%s::TIMESTAMP'}
mempool_status_bucket_keys = {'tx_feerate_dist': '%s::JSONB', 'tx_day_dist': '%s::JSONB',
                              'block_height': '%s::INT', 'creation_time': '%s::TIMESTAMP'}
mempool_btc_estimatefee_keys = {'estimatefee': '%s::JSONB',
                                'block_height': '%s::INT', 'creation_time': '%s::TIMESTAMP'}


@Singleton
class RepositoryRDBMS:
    __conn = None

    def __init__(self):
        logger.info(">>> Connecting to the database")
        json_str = open(ApplicationPaths.config() + "db_auth.json").read()
        db_auth = json.loads(json_str)
        self.__conn = self.__connect_database(host=db_auth['host'],
                                              port=db_auth['port'],
                                              user=db_auth['user'],
                                              password=db_auth['password'], db=db_auth['db'])
        logger.info(
            f">>> Database {db_auth['db']} connected on server {db_auth['host']}:{db_auth['port']})")

    def __connect_database(self, host, port, user, password, db):
        conn_string = f"host={host} port={port} dbname={db} user={user} password={password}"
        conn = psycopg2.connect(conn_string)
        return conn

    def persist_raw_mempool(self, raw_mempool, raw_mempool_info, raw_gbt, block_height, creation_time):
        data = (json.dumps(raw_mempool), json.dumps(raw_mempool_info),
                json.dumps(raw_gbt), block_height, creation_time)
        sql = f"INSERT INTO {table_mempool_raw_data} ({','.join(list(mempool_raw_data_keys.keys()))}) VALUES ({','.join(mempool_raw_data_keys.values())});"
        self.__persist(sql=sql, data=data)

    def persist_status_time_dist(self, tx_unconfirmed, tx_size, tx_fee, tx_delay, block_height, creation_time):
        data = (json.dumps(tx_unconfirmed), json.dumps(tx_size), json.dumps(
            tx_fee), json.dumps(tx_delay), block_height, creation_time)
        sql = f"INSERT INTO {table_mempool_status_time_dist} ({','.join(list(mempool_status_time_dist_keys.keys()))}) VALUES ({','.join(mempool_status_time_dist_keys.values())});"
        self.__persist(sql=sql, data=data)

    def persist_status_feerate_dist(self, tx_info, block_height, creation_time):
        data = (json.dumps(tx_info), block_height, creation_time)
        sql = f"INSERT INTO {table_mempool_status_feerate_dist} ({','.join(list(mempool_status_feerate_dist_keys.keys()))}) VALUES ({','.join(mempool_status_feerate_dist_keys.values())});"
        self.__persist(sql=sql, data=data)

    def persist_status_bucket(self, tx_feerate_dist, tx_day_dist, block_height, creation_time):
        data = (json.dumps(tx_feerate_dist), json.dumps(
            tx_day_dist), block_height, creation_time)
        sql = f"INSERT INTO {table_mempool_status_bucket} ({','.join(list(mempool_status_bucket_keys.keys()))}) VALUES ({','.join(mempool_status_bucket_keys.values())});"
        self.__persist(sql=sql, data=data)

    def persist_btc_estimatefee(self, estimatefee, block_height, creation_time):
        data = (json.dumps(estimatefee), block_height, creation_time)
        sql = f"INSERT INTO {table_mempool_btc_estimatefee} ({','.join(list(mempool_btc_estimatefee_keys.keys()))}) VALUES ({','.join(mempool_btc_estimatefee_keys.values())});"
        self.__persist(sql=sql, data=data)

    def __persist(self, sql, data):
        try:
            cursor = self.__conn.cursor()
            cursor.execute(sql, data)
            #execute_batch(cursor, sql, data, page_size=1)
            self.__conn.commit()
        except Exception as e:
            print('>>> __persist', e)
            print(traceback.print_exc())

    def get_status_bucket(self):
        sql = f"SELECT {','.join(list(mempool_status_bucket_keys.keys()))} FROM {table_mempool_status_bucket} ORDER BY creation_time DESC LIMIT 1;"
        data = self.__select(sql=sql)
        return dict(zip(mempool_status_bucket_keys.keys(), data))

    def get_status_feerate_dist(self):
        sql = f"SELECT {','.join(list(mempool_status_feerate_dist_keys.keys()))} FROM {table_mempool_status_feerate_dist} ORDER BY creation_time DESC LIMIT 1;"
        data = self.__select(sql=sql)
        return dict(zip(mempool_status_feerate_dist_keys.keys(), data))

    def get_btc_estimatefee(self):
        sql = f"SELECT {','.join(list(mempool_btc_estimatefee_keys.keys()))} FROM {table_mempool_btc_estimatefee} ORDER BY creation_time DESC LIMIT 1;"
        data = self.__select(sql=sql)
        return dict(zip(mempool_btc_estimatefee_keys.keys(), data))

    def __select(self, sql):
        response = {}
        try:
            cursor = self.__conn.cursor()
            cursor.execute(sql)
            response = cursor.fetchone()
        except Exception as e:
            print('>>> __select', e)
            print(traceback.print_exc())
        return response
