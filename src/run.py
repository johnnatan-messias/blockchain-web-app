import argparse

from microservices import MicroServiceFactory
from scheduler import Scheduler
from utils import ApplicationPaths, LoggerFactory, Pool

logger = LoggerFactory.get_logger("logger_main_application")


def main(args):
    pool = start_proc_pool()
    if 'api' in args.routine:
        sched = start_scheduler()

    start_micro_service(args=args, logger=logger)
    if 'api' in args.routine:
        sched.stop()

    pool.terminate()


def start_scheduler():
    sched = Scheduler.Instance()
    sched.start()
    return sched


def start_proc_pool():
    pool = Pool.Instance(n_processes=10, save_results=True)
    logger.info(f"Pool ID: {pool.get_class_id()}")
    return pool


def start_micro_service(args, logger):
    context = (
        ApplicationPaths.config('security/cert.pem'),
        ApplicationPaths.config('security/key.pem')
    ) if bool(args.ssl) else None

    app = MicroServiceFactory.get_application(args.routine)

    logger.info("APPLICATION STARTED! ")
    app.run(host=args.host, port=args.port, ssl_context=context, threaded=True)
    logger.info("APPLICATION ABORTED! ")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description='Bitcoin MemPool Web-based Application')
    parser.add_argument('--routine', type=str, nargs='+',
                        default='api'
                        )
    parser.add_argument('--ssl', type=int, default=0, choices=[0, 1])
    parser.add_argument('--host', type=str, default='127.0.0.1')
    parser.add_argument('--port', type=int, default=5000)

    args = parser.parse_args()
    main(args)
