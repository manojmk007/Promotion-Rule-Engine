import time
from threading import Lock

class Metrics:
    def __init__(self):
        self.total_evaluations = 0
        self.hits = 0
        self.misses = 0
        self.total_latency_ns = 0
        self.lock = Lock()
    
    def record_evaluation(self, hit, latency_ns):
        with self.lock:
            self.total_evaluations += 1
            if hit:
                self.hits += 1
            else:
                self.misses += 1
            self.total_latency_ns += latency_ns
    
    def get_metrics(self):
        with self.lock:
            avg_latency_ms = (self.total_latency_ns / self.total_evaluations / 1e6) if self.total_evaluations else 0
            return {
                'total_evaluations': self.total_evaluations,
                'hits': self.hits,
                'misses': self.misses,
                'average_latency_ms': round(avg_latency_ms, 2)
            }
    
    def reset(self):
        with self.lock:
            self.total_evaluations = 0
            self.hits = 0
            self.misses = 0
            self.total_latency_ns = 0