from apscheduler.jobstores.memory import MemoryJobStore
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from utils import LoggerFactory
from utils.singleton import Singleton

logger = LoggerFactory.get_logger("logger_scheduler")


@Singleton
class Scheduler():
    def __init__(self):
        self.__scheduler = BackgroundScheduler(
            jobstores={
                'default': MemoryJobStore()
            },
        )

    def start(self):
        import scheduler.rules
        logger.info("Starting scheduler...")
        self.__scheduler.start()

    def stop(self):
        self.__scheduler.shutdown()

    def get_scheduler(self):
        return self.__scheduler

    def add_rule(self, **time_kwargs):
        def inner(func):
            trigger = CronTrigger(**time_kwargs)
            self.__scheduler.add_job(func, trigger, replace_existing=True)
            return func

        return inner
