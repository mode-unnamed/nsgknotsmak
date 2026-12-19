import time
class Timer:
    def enter(self):
        self.start = time.time()
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        ellapsed = time.time() - self.start
        print(f'время выполнения: {ellapsed:.2f} сек')
        return False
with Timer():
    time.sleep(1.5)