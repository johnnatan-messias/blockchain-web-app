from queue import Queue
from threading import Thread


class Worker(Thread):
    def __init__(self, tasks, results, save_results):
        Thread.__init__(self)
        self.tasks = tasks
        self.results = results
        self.daemon = True
        self.save_results = save_results
        self.start()

    def run(self):
        while True:
            func, args, kargs = self.tasks.get()
            try:
                if self.save_results:
                    self.results.put(func(*args, **kargs))
                else:
                    func(*args, **kargs)
            except Exception as e:
                print('>>> ThreadPool', e)
            self.tasks.task_done()


class ThreadPool:
    def __init__(self, num_threads, save_results=True):
        self.tasks = Queue(num_threads)
        self.results = Queue()
        self.save_results = save_results
        for _ in range(num_threads):
            Worker(self.tasks, self.results, self.save_results)

    def add_task(self, func, *args, **kargs):
        self.tasks.put((func, args, kargs))

    def wait_completion(self):
        self.tasks.join()
        return self.tasks

    def get_results(self):
        ls = list()
        while not self.results.empty():
            ls.append(self.results.get())
        return ls
