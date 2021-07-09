
DROP TABLE blockchain_mempool_status_time_dist;
DROP TABLE blockchain_mempool_status_feerate_dist;
DROP TABLE blockchain_mempool_status_bucket;
DROP TABLE blockchain_mempool_raw_data;


CREATE TABLE blockchain_mempool_status_time_dist
(
    tx_unconfirmed JSONB NOT NULL,
    tx_size JSONB NOT NULL,
    tx_fee JSONB NOT NULL,
    tx_delay JSONB NOT NULL,
    block_height INT NOT NULL,
    creation_time TIMESTAMP NOT NULL,
    PRIMARY KEY(creation_time)
);

CREATE TABLE blockchain_mempool_status_feerate_dist
(
    tx_info JSONB NOT NULL,
    block_height INT NOT NULL,
    creation_time TIMESTAMP NOT NULL,
    PRIMARY KEY(creation_time)
);

CREATE TABLE blockchain_mempool_status_bucket
(
    tx_feerate_dist JSONB NOT NULL,
    tx_day_dist JSONB NOT NULL,
    block_height INT NOT NULL,
    creation_time TIMESTAMP NOT NULL,
    PRIMARY KEY(creation_time)
);

CREATE TABLE blockchain_mempool_raw_data
(
    raw_mempool JSONB NOT NULL,
    raw_mempool_info JSONB NOT NULL,
    raw_gbt JSONB NOT NULL,
    block_height INT NOT NULL,
    creation_time TIMESTAMP NOT NULL,
    PRIMARY KEY(creation_time)
);

CREATE TABLE blockchain_mempool_btc_estimatefee
(
    estimatefee JSONB NOT NULL,
    block_height INT NOT NULL,
    creation_time TIMESTAMP NOT NULL,
    PRIMARY KEY(creation_time)
);
