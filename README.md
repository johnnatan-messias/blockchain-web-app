# Bitcoin Mempool Crawler Project


## How to run
----------
Our node is running on `twitter-crawl08` machine. Therefore, in order to run our framework, we need to create an SSH tunnel in our machine to communicate with the `twitter-crawl08`.

With the following command, you will be able to use access our blockchain node on your machine:

```bash
ssh -N -f -L 8332:localhost:8332 your_mpi_username@twitter-crawl08
```

This is an example of how to redirect the traffic from `twitter-crawl08` machine to your laptop. 

Basically, our node uses port 8332.

Once you already have access to our node, you will be able to execute the framework via [https://127.0.0.1:5000/](https://127.0.0.1:5000/).
First, please execute the server:

```bash
cd src
python run.py --routine api web-app
```
or
```bash
make run
```


## What's New
----------

- Initial commit

## Ask a Question
----------

- For reporting bugs please use the [bitcoin-mempool-crawler/-/issues](https://gitlab.mpi-sws.org/blockchain/bitcoin-mempool-crawler/-/issues) page.

In case of any issue, please feel free to contact me at johnme@mpi-sws.org

## License
----------

TBA