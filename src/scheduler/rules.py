from services import MempoolService, UpdateService
# Set Scheduler jobs Here
from utils.logger_factory import LoggerFactory

from scheduler import Scheduler

scheduler = Scheduler.Instance()


logger_service_mempool = LoggerFactory.get_logger("logger_service_mempool")

auth = ('john', 'bitcoinjohnmejohnmpi')
api_url = "http://127.0.0.1:8332/"

# @scheduler.add_rule(minute='*/1')


def run_scheduled_mempool_service():
    try:
        logger_service_mempool.info("STARTED: Service - service 1")
        #mempool_service = MempoolService(auth=auth, api_url=api_url)
        # mempool_service.run()

        logger_service_mempool.info("END: Service - service 1")
    except Exception:
        logger_service_mempool.error(
            "FAILURE while running Service - service 1:", exc_info=True)


@scheduler.add_rule(minute='*/2')
def run_update_data():
    try:
        logger_service_mempool.info("STARTED: Updating data - run_update_data")
        update_service = UpdateService(auth=auth, api_url=api_url)
        update_service.run()
        logger_service_mempool.info("END: Service - service 1")
        del(update_service)
    except Exception:
        logger_service_mempool.error(
            "FAILURE while running Service - service 1:", exc_info=True)
